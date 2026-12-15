# Dispatch specialist assignments

## Eligibility

Read the current private snapshot, readiness records, prepared missions, adopted authority, and actual worker capabilities. The artifact assembler's dispatch plan describes candidate work; it is not a launch receipt. Use [the artifact contract](../docs/artifacts.md) for states and evidence.

Evaluate missions independently. Require adequate scope, supporting context, available execution capabilities, the relevant action grants, and an ownership mechanism. Synthetic examples cannot authorize automatic launches. A missing telemetry integration may block SRE while source assessment proceeds.

## Launch procedure

1. Reconcile existing assignments and receipts before dispatching. Repeated events or resumed sessions must not create duplicate workers for the same assignment.
2. Establish an atomic claim or externally enforced serialization within the adopted concurrency limit. Give each worker an isolated output/workspace scope.
3. Use a worker-launch tool actually provided by the host. Supply the trusted static role instructions separately from the mission and untrusted context data, together with scoped tools and budget.
4. Record the returned worker/session identity, assignment, snapshot revision, ownership, and actual launch result. A queued or accepted request does not establish task completion.
5. Collect checkpoints and results, then route required independent review or verification through separate invocations.

## Fallback and continuation

If the host lacks a launch facility, leave the mission prepared and report the missing capability precisely. Do not describe saved prompts or plans as running agents.

The discovery session may take a Principal assessment as a new recorded assignment when existing authority permits it. This transition does not become an independent review of its own prior work. Continue other eligible work within budget and preserve durable handoffs for every launched or blocked assignment.
