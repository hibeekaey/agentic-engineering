# Worker dispatch contract

The host adapter receives a mission, trusted role instructions, a private context bundle reference, scoped tool capabilities, adopted authority, workspace, and budget. It returns an actual job/session identifier and launch time if a worker was started.

Before calling it, verify the mission's evidence-backed readiness, required capabilities, granted read-only launch authority, seed auto-start setting, available concurrency, and ownership. Recheck mutable state at launch; a stale prepared plan is not a permanent authorization.

Record each real dispatch receipt in the private workspace. Reuse a stable mission/run identity to prevent duplicate launches. A file containing a mission or a proposed command is not a launch receipt. The helper's dispatch plan explicitly requires host calls and does not start processes.

If the host lacks dispatch, keep the mission prepared and report the limitation. The current session may take an eligible Principal assessment as a recorded assignment, but that does not create parallel workers or independent verification.

Initial assessments use external reads and private output writes. Code changes, issue mutations, deployments, and remediation require the appropriate adopted authority and a scoped delivery or incident mission.

A production runner needs shared atomic ownership, cancellation, time/cost enforcement, durable checkpoints, and recovery. The helper's local assembly lock is not a distributed worker lock. Continuous scheduling is an external runtime responsibility.
