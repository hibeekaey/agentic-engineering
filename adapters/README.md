# Adapter interfaces

Adapters bind generic capabilities to tools actually available in a host. The core schema does not require a particular source-control, cloud, telemetry, issue, or model provider.

| Capability | Required evidence |
| --- | --- |
| `source.read` | Authenticated identity, authorized repository scope, readable metadata/files, pagination coverage. |
| `infrastructure.read` | Authorized account/project/cluster, live inventory result, query time and coverage. |
| `telemetry.read` | Relevant service/environment access and bounded query evidence. |
| `browser.test_isolated` | Authorized test origin, isolated account/fixtures, and usable browser execution. |
| `evidence.write_private` | A writable private destination with appropriate access. |
| `worker.dispatch` | A real host facility that starts a worker and returns a session/job receipt. |

Capabilities are observations, not permission grants. An available capability must include an evidence reference. Scope, mission authority, budgets, and required preconditions still apply.

Source and infrastructure adapters must return normalized resources, evidence, and coverage. Exhaust pagination or report partial coverage. Stable resource IDs include provider and account boundaries. Never label inspected IaC as live infrastructure inventory.

The source examples below are read procedures for a connected agent, not bundled SDK implementations:

- [GitHub source discovery](source/github.md)
- [Generic Git/source discovery](source/generic.md)
- [Kubernetes inventory](infrastructure/kubernetes.md)
- [Generic infrastructure inventory](infrastructure/generic.md)
- [Worker dispatch](workers.md)
- [Coding-agent entry points](hosts.md)

An issue-tracker adapter can search, correlate, create, and update authorized work items; initial bootstrap may use a private backlog artifact when no issue tracker is connected. A telemetry adapter supplies bounded metrics/logs/traces with query definitions and timestamps. These optional integrations should not be mandatory dependencies of discovery.
