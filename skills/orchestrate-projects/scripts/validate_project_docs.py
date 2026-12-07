#!/usr/bin/env python3
"""Check orchestrate-projects and plan-outcomes Markdown artifacts for structural contradictions."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

BASE_STATES = {"not_started", "in_progress", "blocked", "complete", "deferred", "cancelled"}
TERMINAL_STATES = {"complete", "blocked", "deferred", "cancelled"}
RESULT_STATES = {"pass", "fail", "blocked", "pending"}
UNFINISHED_STATES = {"not_started", "in_progress", "blocked"}
CONTRADICTORY_CELLS = {"fail", "blocked", "open", "pending", "no"}

PLACEHOLDER_RE = re.compile(r"<(?!https?://)[^<>\n]+>")
STATE_RE = re.compile(
    r"^- (?P<label>Status|Final status):[ \t]*(?P<value>[^\n]*)$",
    re.MULTILINE,
)
RESULT_RE = re.compile(
    r"^- (?P<label>Verification result|Completion result):[ \t]*(?P<value>[^\n]*)$",
    re.MULTILINE,
)
UNCHECKED_RE = re.compile(r"^[ \t]*[-*] \[ \] ", re.MULTILINE)


def clean(raw: str) -> str:
    return raw.strip().strip("`").strip().lower()


def without_examples(text: str) -> str:
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.DOTALL)
    text = re.sub(
        r"^ {0,3}(?P<fence>(?P<marker>`|~)(?P=marker){2,})[^\n]*\n"
        r".*?(?:^ {0,3}(?P=fence)(?P=marker)*[ \t]*(?:\n|\Z)|\Z)",
        "",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    return text


def artifact_kind(text: str) -> str:
    first_line = text.lstrip("\ufeff\r\n").splitlines()[0] if text.strip("\ufeff\r\n") else ""
    if first_line.startswith("# Outcome Plan:"):
        return "outcome"
    if first_line.startswith("# Task Plan:"):
        return "task"
    if first_line.startswith("# Project Roadmap:"):
        return "roadmap"
    return "custom"


def section(text: str, heading: str) -> str:
    pattern = rf"^## {re.escape(heading)}[ \t]*\n(.*?)(?=^## |\Z)"
    match = re.search(pattern, text, flags=re.MULTILINE | re.DOTALL)
    return match.group(1) if match else ""


def values(text: str, label: str) -> list[str]:
    pattern = rf"^- {re.escape(label)}:[ \t]*(?P<value>[^\n]*)$"
    return [clean(m.group("value")) for m in re.finditer(pattern, text, flags=re.MULTILINE)]


def table_cells(text: str, heading: str, col_names: set[str]) -> list[str]:
    body = section(text, heading)
    lines = [line.strip() for line in body.splitlines() if line.strip().startswith("|")]
    if len(lines) < 3:
        return []
    header = [cell.strip().lower() for cell in lines[0].strip("|").split("|")]
    indices = [i for i, name in enumerate(header) if name in col_names]
    if not indices:
        return []
    found: list[str] = []
    for row in lines[2:]:
        cells = [clean(cell) for cell in row.strip("|").split("|")]
        for idx in indices:
            if idx < len(cells) and cells[idx]:
                found.append(cells[idx])
    return found


def validate(path: Path) -> list[str]:
    try:
        raw = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return [f"cannot read UTF-8 Markdown: {exc}"]

    text = without_examples(raw)
    kind = artifact_kind(text)
    if kind == "custom":
        return ["unsupported artifact type; expected '# Outcome Plan:', '# Task Plan:', or '# Project Roadmap:'"]

    errors: list[str] = []
    placeholders = PLACEHOLDER_RE.findall(text)
    if placeholders:
        preview = ", ".join(placeholders[:3])
        suffix = "..." if len(placeholders) > 3 else ""
        errors.append(f"unresolved placeholders: {preview}{suffix}")

    for match in STATE_RE.finditer(text):
        label = match.group("label")
        state = clean(match.group("value"))
        allowed = TERMINAL_STATES if label == "Final status" else BASE_STATES
        if state == "partial":
            errors.append("'partial' is not a valid state")
        elif state not in allowed:
            errors.append(f"invalid {label.lower()} '{state}'")

    for match in RESULT_RE.finditer(text):
        label = match.group("label")
        res = clean(match.group("value"))
        if res not in RESULT_STATES:
            errors.append(f"invalid {label} '{res}'")

    final_statuses = values(text, "Final status")
    if len(final_statuses) > 1:
        errors.append("duplicate Final status")
    final = final_statuses[0] if final_statuses else ""

    if kind == "outcome":
        if final_statuses:
            errors.append("Outcome Plan defines planned acceptance, not implementation closeout")
        if not section(text, "Acceptance criteria").strip():
            errors.append("Outcome Plan requires an 'Acceptance criteria' section")
        return errors

    if kind == "task":
        statuses = values(text, "Status")
        if len(statuses) != 1:
            errors.append("Task Plan requires exactly one Status")
        if final == "complete":
            ver_results = values(text, "Verification result")
            if ver_results != ["pass"]:
                errors.append("completed Task Plan requires 'Verification result: pass'")
            if not values(text, "Verification summary"):
                errors.append("completed Task Plan requires a non-empty 'Verification summary'")

    if kind == "roadmap":
        workstream_ids = table_cells(text, "Workstreams and dependencies", {"id"})
        if len(workstream_ids) != len(set(workstream_ids)):
            errors.append("duplicate workstream IDs")
        ws_states = table_cells(text, "Workstreams and dependencies", {"status"})
        for ws in ws_states:
            if ws not in BASE_STATES:
                errors.append(f"invalid workstream status '{ws}'")
            elif final == "complete" and ws in UNFINISHED_STATES:
                errors.append(f"project is complete while workstream is '{ws}'")
        if final == "complete":
            comp_results = values(text, "Completion result")
            if comp_results != ["pass"]:
                errors.append("completed Project Roadmap requires 'Completion result: pass'")
            if not values(text, "Completion summary"):
                errors.append("completed Project Roadmap requires a non-empty 'Completion summary'")

    if final == "complete":
        if UNCHECKED_RE.search(text):
            errors.append("final status is complete while unchecked items remain")
        for heading in ("Current state", "Acceptance and evidence", "Workstreams and dependencies", "Closeout"):
            contradictions = sorted(
                set(table_cells(text, heading, {"status", "result", "evidence"})) & CONTRADICTORY_CELLS
            )
            if contradictions:
                errors.append(f"completion contradicts {heading}: " + ", ".join(contradictions))

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate plan and roadmap Markdown artifacts.")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()

    failed = False
    for path in args.files:
        errors = validate(path)
        failed |= bool(errors)
        if errors:
            print(f"[FAIL] {path}")
            for err in errors:
                print(f"  - {err}")
        else:
            print(f"[VALID] {path} (structure only; verify evidence and authority separately)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
