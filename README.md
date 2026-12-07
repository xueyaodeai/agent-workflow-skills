# Agent Workflow Skills

Compact, reusable agent skills for planning, bug diagnosis/repair, multi-session project coordination, clean handoffs, and clutter-free UI copy.

## Skills

| Skill | Purpose |
| --- | --- |
| `plan-outcomes` | Turn goals into sourced requirements, clear tradeoffs, stages, and decidable acceptance criteria. |
| `fix-issue` | Independently reproduce reported bugs, isolate root causes, and verify repairs with old-fails/new-passes checks. |
| `orchestrate-projects` | Keep multi-session or multi-task work resumable with one task plan or roadmap and evidence-backed closeout. |
| `prepare-agent-handoff` | Package only the missing context into a self-contained handoff contract for another agent, schedule, or evaluation. |
| `clean-ui-copy` | Keep frontend interfaces free of redundant prose that explains the page, layout, controls, or displayed data. |

Each skill is self-contained under `skills/<skill-name>/` with its own triggering metadata, workflow, and optional references or assets.

## Versions

Each `SKILL.md` declares `metadata.version`. Bump the version of every skill whose instructions or assets change in a user-visible way, and leave it unchanged for tests, docs, and repository-only edits.

## Install

Inspect available skills:

```bash
npx skills add xueyaodeai/agent-workflow-skills --list
```

Install one skill globally for a specific agent:

```bash
npx skills add xueyaodeai/agent-workflow-skills --skill orchestrate-projects -g -a codex -y
```

Replace `orchestrate-projects` with another listed skill as needed. Repeat `-a` for each host (`cursor`, `claude-code`, `codex`).

## Optional personal defaults

[`templates/common/AGENTS.md`](templates/common/AGENTS.md) is a compact personal working agreement for any agent. It is not repository guidance and is not installed by `npx skills add`.

The template covers high-frequency delivery, engineering restraint, verification, and communication defaults, while heavier planning, project coordination, independent review, and UI copy guidance live in their dedicated skills. Review and adapt authority rules (such as active PR/MR follow-up pushes and local commit policy) before copying or symlinking into `AGENTS.md` or `CLAUDE.md`.

For Codex, point the personal guidance file at this template so edits stay in the repo:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}"
ln -sfn "$PWD/templates/common/AGENTS.md" "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
```

## Validation

Run the repository checks with Python 3.10 or later:

```bash
python3 -m pip install -r tests/requirements.txt
python3 scripts/validate_skill_metadata.py
python3 -m unittest discover -s tests -v
```

For materialized plan or roadmap documents:

```bash
python3 skills/orchestrate-projects/scripts/validate_project_docs.py path/to/task-plan.md
```

The suite checks document contradictions and prompt consistency, not real model behavior. See [tests/README.md](tests/README.md) for behavioral cases and evaluation guidance, and [docs/prompt-guidance.md](docs/prompt-guidance.md) for prompt design rationale. Note that these prompts and static checks are not a tool-level permission enforcement system, and installing a skill alone does not install a universal rule.

## Credits

`plan-outcomes` draws on dependency-ordered questions from [grilling](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) and scenario clarification from [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md).

## License

[MIT](LICENSE)
