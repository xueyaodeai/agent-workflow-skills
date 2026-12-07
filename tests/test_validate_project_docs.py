"""Structural contradiction checks for plan and roadmap Markdown artifacts."""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'skills/orchestrate-projects/scripts/validate_project_docs.py'
SPEC = importlib.util.spec_from_file_location('validate_project_docs', SCRIPT)
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)

VALID_TASK = """
# Task Plan: Export repair

## Objective
- Why: Restore CSV export for existing callers.
- Observable result: Selected rows export exactly once.
- Scope and boundary: Exporter module only; local commit.

## Current state
- Status: in_progress
- Progress and gap: Reproduced empty-selection bug; patch pending.
- Next action: Apply guard and run regression test.

## Approach and steps
- Approach: Guard empty slice in exporter.
- [ ] Add regression test and fix empty guard.

## Acceptance and evidence
- Planned checks: Two-row and empty-selection fixtures pass.
"""

VALID_CLOSED_TASK = """
# Task Plan: Export repair

## Objective
- Why: Restore CSV export for existing callers.

## Current state
- Status: complete

## Approach and steps
- [x] Add regression test and fix empty guard.

## Closeout
- Final status: complete
- Verification result: pass
- Verification summary: Fixtures pass at abc123.
"""

VALID_OUTCOME = """
# Outcome Plan: Export repair

## Goal and scope
- Why: Restore CSV export.

## Acceptance criteria
| ID | Scenario and action | Observable pass condition | Verification method |
|---|---|---|---|
| A1 | Export two rows | IDs match exactly | Unit test |
"""

VALID_ROADMAP = """
# Project Roadmap: Billing sync

## Outcome and scope
- Why: Keep billing snapshots aligned.

## Current state
- Status: complete

## Completion criteria
- [x] A1: Nightly sync passes on trunk.

## Workstreams and dependencies
| ID | Workstream / task | Owner or plan link | Depends on | Status | Evidence |
|---|---|---|---|---|---|
| W1 | Parser fix | task-1.md | none | complete | run-101 |

## Closeout
- Final status: complete
- Completion result: pass
- Completion summary: Verified in run-101.
"""


def check(text: str) -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'doc.md'
        path.write_text(textwrap.dedent(text).lstrip(), encoding='utf-8')
        return VALIDATOR.validate(path)


class ValidateProjectDocsTests(unittest.TestCase):
    def test_valid_documents_pass(self) -> None:
        for name, doc in (
            ('task', VALID_TASK),
            ('closed_task', VALID_CLOSED_TASK),
            ('outcome', VALID_OUTCOME),
            ('roadmap', VALID_ROADMAP),
        ):
            with self.subTest(name=name):
                self.assertEqual(check(doc), [])

    def test_rejects_unresolved_placeholders_and_partial_state(self) -> None:
        self.assertTrue(any('unresolved placeholders' in e for e in check(VALID_TASK + '\n- Note: <fill me>\n')))
        bad_state = VALID_TASK.replace('Status: in_progress', 'Status: partial')
        self.assertTrue(any('partial' in e for e in check(bad_state)))

    def test_rejects_complete_task_with_unchecked_items_or_missing_pass(self) -> None:
        unchecked = VALID_CLOSED_TASK.replace('[x]', '[ ]')
        self.assertTrue(any('unchecked items' in e for e in check(unchecked)))
        not_pass = VALID_CLOSED_TASK.replace('Verification result: pass', 'Verification result: pending')
        self.assertTrue(any('Verification result: pass' in e for e in check(not_pass)))

    def test_rejects_outcome_plan_with_final_status_or_missing_acceptance(self) -> None:
        with_closeout = VALID_OUTCOME + '\n## Closeout\n- Final status: complete\n'
        self.assertTrue(any('Outcome Plan defines planned acceptance' in e for e in check(with_closeout)))
        no_acc = '# Outcome Plan: Empty\n\n## Goal and scope\n- Why: Test.\n'
        self.assertTrue(any('Acceptance criteria' in e for e in check(no_acc)))

    def test_rejects_complete_roadmap_with_unfinished_workstream_or_duplicate_ids(self) -> None:
        unfinished = VALID_ROADMAP.replace('| complete |', '| in_progress |')
        self.assertTrue(any('workstream is' in e for e in check(unfinished)))
        dup = VALID_ROADMAP.replace(
            '| W1 | Parser fix | task-1.md | none | complete | run-101 |',
            '| W1 | Parser fix | task-1.md | none | complete | run-101 |\n'
            '| W1 | Second | task-2.md | none | complete | run-102 |',
        )
        self.assertTrue(any('duplicate workstream IDs' in e for e in check(dup)))

    def test_ignores_html_comments_and_fenced_examples(self) -> None:
        doc = VALID_CLOSED_TASK + '\n<!-- <placeholder> -->\n```md\n- [ ] example\n- Status: partial\n```\n'
        self.assertEqual(check(doc), [])

    def test_cli_exit_codes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ok_path = Path(tmp) / 'ok.md'
            bad_path = Path(tmp) / 'bad.md'
            ok_path.write_text(VALID_CLOSED_TASK.lstrip(), encoding='utf-8')
            bad_path.write_text('# Unknown Doc\n', encoding='utf-8')
            ok_run = subprocess.run([sys.executable, str(SCRIPT), str(ok_path)], capture_output=True, text=True)
            bad_run = subprocess.run([sys.executable, str(SCRIPT), str(bad_path)], capture_output=True, text=True)
            self.assertEqual(ok_run.returncode, 0, ok_run.stderr)
            self.assertIn('[VALID]', ok_run.stdout)
            self.assertEqual(bad_run.returncode, 1, bad_run.stderr)
            self.assertIn('[FAIL]', bad_run.stdout)


if __name__ == '__main__':
    unittest.main()
