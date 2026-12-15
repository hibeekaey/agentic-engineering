# Ecosystem Agents

**Discover an engineering ecosystem, generate the context it needs, and hand focused missions to coding agents.**

Ecosystem Agents is an open-source bootstrap framework for software engineering agents. Start with the organizations, repositories, and infrastructure accounts you authorize an agent to inspect. A Discovery Agent uses its connected tools to build a private context bundle, assess readiness, and launch eligible specialist assignments through the host's worker capabilities.

No prewritten service catalog is required. The framework is independent of a company, application stack, cloud, issue tracker, observability vendor, coding-agent model, or agent host.

## Start here

Open this repository in a coding-agent host with source-control and infrastructure tools. Give it the authorized discovery scope and a private workspace outside this checkout, then say:

> Read AGENTS.md and run BOOTSTRAP.md. Discover the repositories and infrastructure within my supplied scope. Generate the context bundle and readiness report, then launch the eligible read-only specialist missions using the connected worker tools. Persist evidence, actual launch receipts, and a handoff. Continue independent work when a capability is unavailable.

The host must already have the relevant authenticated access, or the agent will report the missing connection. Native tools, MCP servers, provider APIs, and installed CLIs can supply the same logical capabilities.

## The first workflow

```mermaid
flowchart TD
    A["Authorized scope and connected tools"] --> B["Discovery Agent"]
    B --> C["Repository and infrastructure observations"]
    C --> D["Private context bundle"]
    D --> E["Readiness and mission planning"]
    E --> F["Eligible specialist workers"]
    E --> G["Explicit blockers and prepared missions"]
    F --> H["Evidence and durable handoffs"]
    H --> D
```

1. Verify actual tool capabilities and account scope.
2. Enumerate repositories and infrastructure with pagination and coverage records.
3. Read relevant manifests, contracts, CI, tests, deployment definitions, and operational metadata.
4. Correlate code, services, environments, infrastructure, and telemetry with evidence.
5. Generate private context, repository playbooks, readiness records, and specialist missions.
6. Dispatch each eligible mission through a real host capability; preserve blockers for the rest.

The source scanner learns repository conventions rather than imposing a directory layout. Infrastructure definitions describe declared state; authenticated infrastructure queries establish observed state. Unknown product intent remains unknown.

## Agent roles

| Role | First responsibility |
| --- | --- |
| Discovery | Build the ecosystem context from authorized evidence and prepare specialists. |
| Principal | Triage findings, establish technical scope, coordinate work, and assess architectural constraints. |
| QA | Establish expected outcomes and safe test fixtures, then check relevant user journeys. |
| SRE | Investigate reliability and deployment signals using scoped operational evidence. |
| Engineer | Assess code and implement accepted missions when the adopted policy permits implementation. |

The initial generated missions are read-only assessments. Implementation and release use the delivery workflow and the owner's adopted authority. Existing authorization persists; the framework does not require a new approval for every routine step.

## What is implemented

| Component | Status in this version |
| --- | --- |
| Agent-led discovery, synthesis, dispatch, triage, delivery, and refresh procedures | Included as host-readable workflows. |
| Provider-neutral artifact contracts and JSON Schemas | Included. |
| Private workspace creation, observation validation, context assembly, and mission preparation | Implemented by the standard-library Python helper. |
| Source and infrastructure adapter guidance | Included, with concrete GitHub and Kubernetes procedures plus generic interfaces. |
| Tool calls against live accounts | Performed by the connected coding-agent host, not by the helper. |
| Starting specialist agent sessions | Performed through the host's actual dispatch tool, when available and authorized. |
| Always-on scheduling, production remediation, or a universal worker SDK | Not implemented by this repository. |

The helper assembles observations collected by an agent. Live discovery and worker execution use the host's connected tools. Prepared, eligible, launched, completed, deployed, and verified are separate states.

## Private generated workspace

Publish the generic framework. Keep actual company context outside its checkout.

| Public framework | Private workspace |
| --- | --- |
| Roles, workflows, schemas, adapter guidance | Real inventory, account/resource identifiers, service relationships |
| Helper code and tests | Discovery snapshots, repository context, operational evidence |
| Synthetic examples | Missions, dispatch receipts, run state, handoffs |

The helper rejects a workspace inside the framework checkout or an ancestor containing it. Ignore rules provide additional protection; they are not the primary boundary. See [privacy and trust](docs/privacy.md).

## Try the offline example

Requires Python 3.10 or later. The helper has no third-party runtime dependencies. From this repository, run:

```bash
python3 scripts/workspace.py init --seed examples/seed.json --workspace ../ecosystem-agents-demo
python3 scripts/workspace.py assemble --workspace ../ecosystem-agents-demo --observations examples/observations.json --capabilities examples/capabilities.json
python3 scripts/workspace.py status --workspace ../ecosystem-agents-demo
```

The example is synthetic, uses fictional identifiers, and cannot request automatic worker launch. It makes no network requests. For real onboarding, let the Discovery Agent create a seed from your authorized scope and collect live observations using the connected tools.

Generated files include discovery and capability snapshots, an ecosystem summary, repository context files, four assessment missions, readiness decisions, a dispatch plan, and provenance. A host uses that bundle to start a role; no generated document is allowed to expand its authority.

## Documentation

- [Getting started](docs/getting-started.md)
- [Architecture](docs/architecture.md)
- [Continuous operating loops](docs/operations.md)
- [Artifact contracts](docs/artifacts.md)
- [Adapter interfaces](adapters/README.md)
- [Privacy and trust](docs/privacy.md)
- [Contribution guide](CONTRIBUTING.md)

Run the focused checks with `python3 -m unittest discover -s tests -v`.

## License

MIT. See [LICENSE](LICENSE).
