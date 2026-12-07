# Agent Workflow Skills

Reusable agent skills for durable project coordination, issue resolution, and evidence-backed handoffs.

## Skills

| Skill | Purpose |
| --- | --- |
| `plan-outcomes` | Turn task or roadmap goals into sourced requirements, phased work, and verifiable stage and final acceptance criteria. |
| `fix-issue` | Independently reproduce reported bugs, establish causes or testable hypotheses, and verify repairs against preserved acceptance scenarios. |
| `orchestrate-projects` | Coordinate long-running projects across tasks, milestones, branches, worktrees, and roadmap transitions. |
| `prepare-agent-handoff` | Package current context into a self-contained execution, schedule, external-model, or evaluation contract. |
| `report-acceptance` | Map agreed acceptance criteria to existing evidence and write an offline HTML acceptance report. |
| `clean-ui-copy` | Keep frontend interfaces free of redundant prose that explains the page, layout, controls, or displayed data. |

Each skill is self-contained under `skills/<skill-name>/` and includes its own triggering metadata, workflow, and optional references or templates.

## Versions

Each `SKILL.md` declares `metadata.version`. Bump the version of every skill whose instructions or assets change in a user-visible way, and leave it unchanged for tests, docs, and repository-only edits. `npx skills add` copies the skill directory, so an installed copy can be compared with the repository by reading that field.

## Execution readiness

Before implementation or implementation dispatch, establish **why**, **what**, **shortest and best paths with the selected approach**, and **complete acceptance criteria**. Direct assignments follow the same rule. Both paths satisfy the same acceptance and may be identical. Reuse existing answers; missing consequential decisions block dependent work, not independently ready and authorized work. Collection, planning, authorization, execution readiness, and completion are distinct.

Each skill carries the guard needed for standalone use. For direct tasks outside a loaded skill, install the personal defaults below into the guidance file your host actually reads; installing a skill alone does not install a universal rule. These prompts and structural checks are not a tool-level permission enforcement system.

## Install

Inspect the available skills:

```bash
npx skills add xueyaodeai/agent-workflow-skills --list
```

Install one skill globally for a specific agent:

```bash
npx skills add xueyaodeai/agent-workflow-skills --skill orchestrate-projects -g -a cursor -y
```

Replace `orchestrate-projects` with another listed skill as needed. Repeat `-a` for each host (`cursor`, `claude-code`, `codex`). Omit `-a` to let the installer target detected agents.

## Optional personal defaults

[`templates/common/AGENTS.md`](templates/common/AGENTS.md) is an opt-in personal working-agreement for any agent. It is not repository guidance and is not installed by `npx skills add`.

The template stays intentionally compact—covering high-frequency delivery, engineering restraint, verification, and communication defaults—while heavier planning, project coordination, independent review, and UI copy rules live in their dedicated skills. Review and adapt authority rules (such as active PR/MR follow-up pushes and local commit policy) before copying or symlinking into `AGENTS.md` or `CLAUDE.md`.

The template's Engineering Restraint rules constrain defensive programming: validate at trust boundaries, rely on established internal contracts, justify fallback/retry/compatibility mechanisms with current needs or specific risks, preserve diagnostic failures, and add abstractions for current callers. `plan-outcomes`, `orchestrate-projects`, and `prepare-agent-handoff` carry the relevant planning, implementation, and handoff constraints for standalone use. For direct coding tasks, load the personal defaults through the host's guidance file.

For Codex, point the personal guidance file at this template so edits stay in the repo:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}"
ln -sfn "$PWD/templates/common/AGENTS.md" "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
```

Run that from the repository root. If `~/.codex/AGENTS.md` already exists as a regular file, replace it only after confirming it has no unique personal guidance.

## Dependencies

All skills in this repository are tool-agnostic; they preserve the permissions and tools available in the active agent environment.

## Validation

Run the repository checks with Python 3.10 or later:

```bash
python3 -m pip install -r tests/requirements.txt
python3 scripts/validate_skill_metadata.py
python3 -m unittest discover -s tests -v
```

For materialized template-shaped documents:

```bash
python3 skills/orchestrate-projects/scripts/validate_project_docs.py path/to/task-plan.md
python3 skills/orchestrate-projects/scripts/validate_project_docs.py --require-ready path/to/task-plan.md
```

The suite checks document contradictions and prompt consistency, not real model behavior. See [tests/README.md](tests/README.md) for supported schemas, migration, behavioral cases, and the live-model evaluation protocol. The repository metadata validator supports the Claude Code invocation extension and checks both host policies for explicit-only skills. The bundled `skill-creator` validator may reject that extension; its result is separate from repository validation. Run local `npx skills` discovery separately before release; report checks not actually run as untested. Prompt design sources and their scope are recorded in [docs/prompt-guidance.md](docs/prompt-guidance.md).

## Credits

`plan-outcomes` draws on dependency-ordered questions from [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) and scenario clarification from [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md).

## License

[MIT](LICENSE)
