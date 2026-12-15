# Deliver and independently verify a change

## Entry

Use an accepted implementation mission with explicit scope, intended outcome, starting revision, required capabilities, adopted authority, budget, and verification. Bootstrap's read-only assessment grant does not authorize product changes. An existing implementation policy can supply authority without another permission request.

Read the current repository instructions, relevant contracts, original evidence, and [artifact contract](../docs/artifacts.md). Claim ownership before mutations and establish an isolated workspace.

## Delivery sequence

1. **Implement:** the engineer reproduces or investigates the issue, makes a scoped change, updates affected contracts, and runs meaningful checks. The Principal coordinates scope and dependencies.
2. **Review independently:** a separate invocation evaluates the current artifact against the original mission. The author cannot supply its own independent approval.
3. **Fix and re-verify:** preserve findings with location, severity, and evidence. Return changes to the implementer and inspect the resulting artifact. Bound attempts and cost; unresolved findings require an authorized disposition or a blocker.
4. **Apply release gates:** the appropriate executor confirms required checks and review decisions cover the current revision. Relevant new commits or base changes invalidate affected evidence.
5. **Deploy and observe:** use the adopted release process, record the actual artifact and environment, and verify the intended outcome. QA and SRE provide the evidence required by the mission.

## Completion and recovery

Prepared, launched, implemented, merged, deployed, and verified are distinct states. Runtime defects remain awaiting verification until the intended deployed behavior is demonstrated. Artifact-only tasks may finish at their defined artifact gate.

Use approved recovery procedures when needed. Preserve commits, evidence, decisions, outstanding gates, and the next action. Release ownership after a durable handoff and remove only safely preserved, mission-owned workspaces.
