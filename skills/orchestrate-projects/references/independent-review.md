# Independent Review

Read only when independent review is triggered (explicitly requested, mandated by rules, or materially affecting public contracts, security/sensitive data, irreversible production effects, or critical fail-closed behavior).

## Setup

Use one fresh read-only reviewer distinct from the implementer when subagents are available. Supply the sourced requirements, assumptions, acceptance-ready snapshot, verification evidence, and blocker threshold—do not prescribe a verdict or fix. Consolidate around one acceptance-ready snapshot instead of reviewing every intermediate step; after blocking fixes, run a targeted recheck with the same reviewer. If no independent reviewer can run, report the gate as pending rather than substituting self-review.

## Evidence and blocking threshold

- Focus on contract violations, missing evidence, material boundary risks, test-oracle/mock validity, and unnecessary complexity within reviewed scope.
- Back correctness defects with a minimal counterexample, existing check, or complete static path (trigger, expected vs. actual, impact). Mark unexecuted static checks as such.
- Separate proven defects from unverified risks and accept zero findings when warranted—do not invent style or hypothetical-future blockers.
- Judge remediation against current live/next-release controls rather than demanding retroactive repair of retired artifacts, and distinguish runtime secrets/cross-trust-zone exposure from same-trust-zone internal data already covered by upstream controls.
- A finding blocks completion only when it violates declared acceptance, a non-deferable rule, or protected existing behavior and existing controls do not cover it. Valid out-of-scope issues not introduced or worsened by the change are warnings or follow-ups.
