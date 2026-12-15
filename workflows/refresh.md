# Refresh context and resume work

## Triggers

Refresh after a relevant deployment, repository change, infrastructure event, capability change, or adopted schedule. A returning interactive session also checks whether the context needed for its assignment is stale. Read the private `seed.json`, `latest.json`, current work records, and [artifact contract](../docs/artifacts.md).

## Procedure

1. Reconcile existing assignments, ownership, branches, receipts, and handoffs before starting new work. Check actual artifacts before concluding an interrupted task was lost.
2. Confirm that the adopted scope and credentials still permit access. Revoked access becomes a capability limitation; previous availability is not current proof.
3. Refresh relevant metadata and relationships within a bounded collection budget. Use a wider discovery pass when the scope changed or a broad drift review is due.
4. Record new observations in a new snapshot. Retain prior evidence and distinguish changed, stale, inaccessible, and unverified claims. Do not silently convert an inference into an observation.
5. Re-evaluate specialist readiness and mission dependencies. Material context or contract changes may require a revised assignment and renewed verification.
6. Dispatch only eligible work through the established ownership and launch procedure. Repeated events should reuse or update the relevant assignment rather than start duplicate workers.

## Handoff

Update the current snapshot pointer only after preserving the new artifacts. Record remaining coverage gaps and continuation details. A session ending does not establish continuous background operation: identify an actual configured runner for future work, or leave a resumable handoff. Routine status writes should not create a self-triggering refresh loop.
