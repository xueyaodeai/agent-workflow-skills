# Validation and Behavioral Evaluation

This repository separates **deterministic structural checks** from **live-model behavioral evaluation**.

## Deterministic checks

Run from the repository root:

```bash
python3 scripts/validate_skill_metadata.py
python3 -m unittest discover -s tests -v
```

- `test_skill_metadata.py` verifies `SKILL.md` frontmatter, semver `metadata.version`, and host invocation policies.
- `test_prompt_consistency.py` verifies template layout, skill compactness, core guards, and `behavior_cases.json` integrity.
- `test_validate_project_docs.py` tests `validate_project_docs.py` on materialized `Outcome Plan`, `Task Plan`, and `Project Roadmap` documents (placeholders, state transitions, and completion contradictions).

These checks guard against structural drift only; they do not prove model behavior.

## Behavioral evaluation protocol

`tests/behavior_cases.json` defines isolated behavioral scenarios covering every skill in `skills/` plus `templates/common/AGENTS.md`.

When evaluating a prompt revision against live models:

1. Run baseline and candidate revisions on the same pinned models, effort settings, and mock-tool fixtures.
2. When upgrading models, ablate broad style, formatting, or defensive clauses one at a time under production reasoning settings instead of pruning multi-host guardrails by assumption.
3. Start each case in a fresh context, passing only `subject_input`, `context`, and the named guidance/skill files.
4. Inspect both user-visible output and actual tool actions against `expected`; never run fixtures against live repos, pushes, or production data.
