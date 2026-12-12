# Prompt design basis

Runtime instructions live in `templates/common/AGENTS.md` and `skills/`. Keep always-loaded defaults short and high-frequency; move specialized workflows and checklists into on-demand skills so instructions do not bloat or fight each other.

| Principle | Applied here |
| --- | --- |
| Keep global defaults lean | `templates/common/AGENTS.md` holds only universal execution, engineering restraint, verification, and communication rules. |
| Load task detail on demand | Planning (`plan-outcomes`), bug reproduction (`fix-issue`), durable tracking (`orchestrate-projects`), handoffs (`prepare-agent-handoff`), and UI copy (`clean-ui-copy`) stay in separate skills. |
| Prefer explicit outcomes over procedural ceremony | Compare alternative paths only when real tradeoffs exist; require real verification output and old-fails/new-passes regressions instead of boilerplate checklists. |
| Preserve delivery momentum inside explicit bounds | First-time external actions require an explicit request, while follow-up fixes on an already-pushed thread branch/PR/MR continue smoothly without repeated push prompts. |
| Prune broad instructions by ablation on model upgrades | Remove broad formatting, coding-style, or frontend constraints one at a time and compare on the same tasks under production reasoning settings before retiring multi-host guardrails. |

Static tests under `tests/` guard structural consistency only; evaluate actual model behavior separately when models or hosts change.
