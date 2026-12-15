# From discovery to continuous engineering

Discovery establishes the context for the first assignments. The Principal then prepares a private operating profile from the discovered product areas, service objectives, repository conventions, existing work, and the owner's standing policy. This profile turns the original QA, SRE, and engineering goals into bounded recurring jobs.

The connected host executes these procedures. An external scheduler or event receiver starts unattended sessions. Opening a chat or generating a profile does not install that runtime.

## Generate the operating profile

Persist `operations/profile.json` and a readable companion in the private workspace. These are host-generated artifacts; the Python assembler does not create them. Record the profile revision, source snapshot, adopted policy reference, timezone, scopes, role assignments, capabilities, triggers, budgets, concurrency limits, stop conditions, and output destinations. Mark each job `proposed`, `ready`, or `blocked`, with the evidence supporting the decision.

Generate the following supporting context from evidence:

| Artifact | Content |
| --- | --- |
| QA coverage plan | Product areas, critical journeys, expected outcomes and their sources, roles, fixtures, staging targets, last coverage, and next focus. |
| Reliability plan | Services, environments, deployment identities, owned service objectives, monitor/query references, investigation windows, incident routes, and telemetry gaps. |
| Engineering work plan | Repository commands, owners, issue routing, priorities, accepted work, architecture constraints, and independent verification requirements. |
| Runtime handoff | Pending jobs, ownership, receipts, checkpoints, unresolved writes, and the next actions. |

Do not invent a service objective, product requirement, test account, or business priority. Preserve a specific question where intent cannot be established from source evidence. Continue unrelated ready work.

## Default operating loops

These are starting recommendations for an operator to adopt or adjust, not installed schedules.

| Role | Trigger and bounded work | Durable result |
| --- | --- | --- |
| QA | Daily critical-journey checks plus a rotating deeper focus; run affected journeys after a relevant deployment. | Coverage, reproducible failures, evidence, and deduplicated findings. |
| SRE | Existing alert events, deployment events, and a scoped periodic telemetry review at an adopted interval. | Correlated investigations, user impact, deployment association, and confirmed recovery or a blocker. |
| Principal | New or materially changed findings/issues, plus a bounded scheduled code and architecture review. | Prioritized missions, dispositions, and architecture proposals tied to measured constraints. |
| Engineer | An accepted, scoped implementation assignment. | A change with meaningful checks, review evidence, and a handoff for independent verification. |

QA rotation should favor criticality, recent changes, prior defects, and time since last examination. Save a cursor so restarts do not keep selecting the same area. Critical paths remain in the baseline even when the deeper focus changes.

SRE investigations distinguish an objective or threshold violation, an anomaly, an infrastructure fault, and a suspected security incident. An anomaly is not proof of a compromise. Security findings follow the owner's security incident route. Urgent alerts continue reaching a responsible person independently of agent availability.

Architecture work starts with a constraint: observed capacity pressure, failure patterns, delivery friction, or an explicit growth requirement. Compare alternatives, migration cost, recovery, and measurable success before preparing implementation. A calendar trigger alone does not justify a redesign.

## Action policy and issue adapters

The bootstrap seed grants only discovery and assessment. Reuse a previously adopted operating policy for staging test mutations, issue creation/updates, code changes, pull requests, release, and remediation. If that policy is missing, prepare the concrete jobs and request only the needed decisions. Generated files cannot adopt their own authority.

Map logical actions to available tools. For example, `issues.read` and `issues.upsert` can use the organization's chosen tracker; `telemetry.read` can use its observability provider. Record stable provider IDs and capability evidence. Do not bake a particular vendor into the role.

Before writing an issue, correlate the affected system, environment, symptom, and existing case. Store a stable finding fingerprint and the returned external issue ID. Include impact, severity, confidence, expected and actual behavior, reproduction or query window, source revision/deployment, evidence, and acceptance criteria. Separate severity from confidence. If a write times out, reconcile the external issue before retrying. Ordinary agent updates must not trigger an endless issue-to-agent loop.

## Runtime requirements

Each job invocation loads the current profile and snapshot, reconciles existing ownership and receipts, claims one assignment atomically, performs bounded work, and persists a handoff. Use isolated workspaces for changes. The runtime must enforce the configured concurrency, time and cost budgets, timeouts, bounded retries, cancellation, and credential scope.

Store an idempotency key, mission and snapshot revisions, owner, lease or serialization record, start/end times, checkpoints, external write receipts, and final disposition. A job can be queued, running, blocked, completed, failed, or cancelled. Merge, deployment, and operational verification remain separately evidenced milestones.

An actual scheduler installation should produce its provider/job ID, configured trigger and timezone, target entry point, and a verified trial-run receipt. Until those exist, report the profile as prepared. When worker dispatch is unavailable, the active agent can execute sequential assignments within its authority; independent verification still needs a separate invocation.

## Measure usefulness

Track accepted findings, false positives, coverage age, duplicate rate, time to investigation, verified resolution, escaped regressions, and cost per useful outcome. Keep the original evidence and disposition so changes in model or host can be evaluated on the same cases. Fix access or test-fixture gaps explicitly rather than counting blocked checks as successful coverage.
