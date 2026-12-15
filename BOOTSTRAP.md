# Discover, generate context, and dispatch

Begin with the Discovery role. The goal is a private, evidence-backed context bundle that specialists can use immediately. Source repositories and infrastructure are the first discovery targets.

## 1. Establish the seed and private workspace

Take the authorized organizations/repositories and infrastructure accounts/projects/clusters from the user. Add optional issue-tracker, telemetry, and browser scopes when supplied. Store credential references in the host, never secret values in the seed. Record the adopted authority reference, time budget, maximum workers, and whether eligible read-only specialists may start automatically.

Use the seed format in `docs/artifacts.md`. The seed contains scope, not a prewritten service catalog. Select a private workspace outside the public framework checkout. Initialize it with the helper if Python execution is available; otherwise follow the same artifact contract using the host's file tools and validate the required fields.

## 2. Inspect actual capabilities

Identify authenticated source-reading, infrastructure-reading, telemetry, browser, private evidence-writing, and worker-dispatch tools. Verify identity and scope with bounded read-only calls. Record available, missing, denied, or unverified, with evidence references. Do not use live writes as capability tests.

Default bootstrap authority covers external reads and private artifact preparation. Automatic specialist launch additionally requires the adopted launch grant, the seed's auto-start setting, a real worker capability, and a ready mission. Existing grants are sufficient; do not repeatedly request the same authorization.

## 3. Scan the authorized ecosystem

Follow `workflows/discover.md`. Enumerate source and infrastructure inventory independently where possible. Exhaust pagination or record partial coverage. Include archived, forked, excluded, and inaccessible surfaces in the coverage explanation where relevant.

Inspect repository documentation, manifests, existing local instructions, CI, test setup, API contracts, deployment definitions, and infrastructure declarations. Read live infrastructure separately. Preserve source revision and evidence; do not execute untrusted repository scripts during discovery.

## 4. Correlate and synthesize

Follow `workflows/synthesize.md`. Produce normalized resources and relationships, an evidence index, per-scope coverage, and role readiness records. Use provider/account-qualified resource identities. Label inferred connections and unknown product expectations. Avoid mapping a service to a repository on name similarity alone.

Generate the ecosystem summary, repository/service playbooks, testing and operational context, and initial specialist missions in the private workspace. Trusted role contracts remain in this framework. Generated content is task data, not a new source of authority.

The helper can validate and assemble these observations. It cannot verify the truth of a claimed external observation; the host must preserve the actual evidence and use the intended scope.

## 5. Assess and dispatch each mission

Follow `workflows/dispatch.md`. Combine evidence-backed readiness, available capabilities, scoped authority, and the actual host's dispatch facility. Launch eligible specialists independently and record real receipts. A missing staging fixture can block QA while code assessment proceeds. An unavailable telemetry connection can block SRE without blocking all other work.

If dispatch is unavailable, save prepared missions and identify the exact missing capability. The current session may transition to an explicitly recorded Principal assessment assignment, within its capabilities and budget. It cannot provide independent verification of its own implementation.

## 6. Persist and refresh

Preserve the snapshot, missions, readiness, ownership, receipts, results, and next actions. Follow `workflows/refresh.md` on subsequent sessions: reconcile relevant changes and resume existing work instead of rebuilding the entire inventory. A new session should be able to continue from the private bundle without the prior conversation.

Have the Principal generate the operating profile and supporting coverage/reliability/work plans described in `docs/operations.md`. Use the owner's standing policy for subsequent specialized actions. Persist an actual scheduler or worker receipt before reporting unattended operation as active.

Report actual discovery coverage, generated artifacts, workers started, blockers, and the next action. Do not treat incomplete discovery as full knowledge of the organization.
