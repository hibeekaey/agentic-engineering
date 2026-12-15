# Architecture

The framework separates trusted procedures, discovered context, tools, and execution state.

## Public framework

Roles and workflows define stable behavior. Schemas define the interchange format. Adapter guidance maps capabilities to actual host tools. The helper validates and materializes a context bundle. The public repository contains no installed organization's inventory or credentials.

## Private ecosystem workspace

A seed declares authorized scope. Discovery produces versioned snapshots containing resources, relationships, evidence, coverage, and readiness. Repository and service context points back to that snapshot. Missions reference the relevant context and adopted authority.

Stable identities include provider/account boundaries. A display name alone cannot safely identify a repository, workload, database, or environment. Keep observed, inferred, unknown, and stale relationships distinct. A declaration in infrastructure-as-code is not proof that a resource is running.

The helper writes immutable per-run snapshots and a latest pointer. Reusing identical inputs under the same run ID reuses the snapshot; conflicting content requires a new ID. Its lock coordinates local artifact assembly, not distributed specialist ownership.

## Agent host and adapters

The host supplies model reasoning, source and infrastructure tools, filesystem/execution access, and optional worker dispatch. The same public contract can be consumed by different coding agents. Host-specific entry files are small pointers to canonical instructions.

An adapter may be a native connector, MCP server, provider API, or CLI. Its contract includes identity, scope, pagination, evidence, and precise failure states. Adapter guidance is not a claim that a provider SDK or all tools are installed.

## Specialist execution

Discovery prepares initial read-only assessment missions for Principal, QA, SRE, and Engineer roles. These roles produce findings and proposed work. Accepted implementation uses a separate mission with the required adopted authority. A separate invocation reviews and verifies a change.

Host dispatch returns the real job/session receipt. A prepared mission is not a launched worker. The runtime maintains ownership leases, budgets, checkpoints, and recovery. Production release and remediation use external controls and approved procedures.

## Ongoing operation

After the initial scan, use incremental discovery and durable handoffs. Deployment, issue, and telemetry events can start bounded specialist work. An external scheduler is required for unattended recurring sessions; the framework does not create one by being cloned.

An interrupted run may have completed an external write. Reconcile the actual artifact/receipt before retrying. Keep direct incident notification independent of model availability.
