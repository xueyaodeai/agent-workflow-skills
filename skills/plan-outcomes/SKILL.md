---
name: plan-outcomes
description: Define requirements, compare options when tradeoffs matter, and set verifiable acceptance criteria. Use for requested planning, milestone design, or consequential scope and acceptance decisions.
metadata:
  version: 2.0.0
---

# Plan Outcomes and Acceptance

Turn goals into sourced requirements, clear execution stages, and decidable pass conditions. For simple tasks, return a concise plan in chat; for multi-stage work, update the active plan or adapt [assets/outcome-plan.md](assets/outcome-plan.md).

Planning requests stay read-only unless implementation is also authorized. Keep durable local plans outside Git under `$(git rev-parse --git-common-dir)/agent/` unless the user asks to track them. When paired with `orchestrate-projects`, write directly into its active task plan or roadmap instead of creating a second file.

## 1. Separate facts, requirements, and assumptions

Inspect decision-relevant code, docs, and runtime state before proposing work, and keep four things distinct:

- **Requirements:** who gets what observable result in which scenario, citing the user request or authoritative constraint.
- **Current state:** verified behavior and concrete gaps (existing code is not automatically the target).
- **Open decisions:** unresolved choices that change scope, interfaces, data handling, cost, or acceptance.
- **Assumptions:** low-risk, reversible defaults with a brief rationale and recheck trigger.

Consider doing nothing, deferring, or reusing existing capabilities when relevant. Do not treat unconfirmed targets, dates, or inherited architecture as requirements.

## 2. Clarify in dependency order

Discover accessible facts first, then ask only the few questions whose answers change downstream branches—ordered by dependency, with impact and a recommended choice. When upstream items or records are incomplete—even in a read-only check—draft the missing content (such as concrete steps, provisional expected checks, or candidate config) from available context, clearly marked `provisional/to-confirm`, before asking the smallest decision question.

Continue planning independent branches while waiting. Never silently convert an unanswered recommendation on a consequential choice into a confirmed decision. Give concrete scenarios and counterexamples for ambiguous terms (e.g., “complete”, “synced”).

## 3. Define acceptance and select the approach

Write decidable pass conditions before listing implementation tasks:

- Cover the happy path plus failure and boundary cases justified by requirements or real risks.
- Name the exact observable check and evidence to obtain—vague goals like “tests pass” or “good UX” are not acceptance criteria.
- Record **checks to perform**, never fictional passing results.

Choose the simplest complete approach that meets full acceptance. Compare alternatives only when real time, cost, risk, or lifecycle tradeoffs exist; do not fabricate a second option when one path is clearly best.

If existing in-repo primitives cannot cover a required architecture change or non-trivial mechanism, first search GitHub or other open-source hosts for actively maintained frameworks or libraries. Evaluate candidates before writing custom code. Compare direct adoption, composing mature building blocks with a thin bridge, and adapting proven designs, and record why leading candidates were selected, adapted, or rejected.

## 4. Work backward to stages and tasks

Split stages only at real dependency, delivery, or independently observable outcome boundaries. Keep near-term tasks executable (action, deliverable, dependencies, acceptance link) and distant work at outcome + refinement trigger.

When promoting a prototype or offline check into mainline or CI, verify that its inputs and credentials exist in the target runtime, reuse repo primitives over local fixtures, confirm a real consumer exists, and retire superseded paths.

## 5. Completeness check

Before returning the plan, verify:

- Every required outcome has owning work and a final pass condition, and every task serves a requirement, verification, or constraint.
- Dependencies are acyclic and executable; non-goals, deferrals, and unmet requirements stay distinct.
- Consequential open decisions explicitly block only their dependent tasks, and plan completion is kept separate from implementation or verification status.
