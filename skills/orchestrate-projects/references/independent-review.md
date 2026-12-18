# Independent Review

Read when independent read-only review is triggered by policy, user request, or high-risk contract/security/production changes.

## Setup

Use one fresh read-only reviewer distinct from the implementer when subagents are available. Supply sourced requirements, assumptions, accepted non-goals or heuristic bounds, one acceptance-ready snapshot, verification evidence, blocker threshold, and a default 2-round budget (1 initial review + at most 1 targeted recheck)—do not prescribe a verdict or fix. On plan reviews, allow conditional approval (`CONDITIONAL GO`) with concrete implementation guardrails instead of bouncing the plan for test-level details. If no independent reviewer can run, report the gate as pending rather than substituting self-review.

## Evidence and blocking threshold

- Focus on contract violations, missing evidence, material boundary risks, test-oracle/mock validity, and unnecessary complexity within reviewed scope.
- Back correctness defects with a minimal counterexample, existing check, or complete static path (trigger, expected vs. actual, impact). Mark unexecuted static checks as such.
- Separate proven defects from unverified risks and accept zero findings when warranted—do not invent style or hypothetical-future blockers.
- Judge remediation against current live/next-release controls rather than demanding retroactive repair of retired artifacts, and distinguish cross-trust-zone exposure from same-trust-zone internal data already covered upstream.
- A finding blocks completion only when it violates declared acceptance, a non-deferable rule, or protected existing behavior uncovered by existing controls. Valid out-of-scope issues not introduced or worsened by the change are warnings or follow-ups.
- Scope targeted rechecks to whether prior blockers closed and whether fixes introduced real regressions—do not reverse-engineer low-probability synthetic counterexamples against the fix patch itself to manufacture new blockers.
- If a second round still surfaces disputed or non-contract edge cases, push back with cost/benefit evidence, record them as known limits or follow-ups, or escalate to the user instead of running a third loop.
