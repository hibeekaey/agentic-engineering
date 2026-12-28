# Agentic Engineering

![Agentic Engineering: engineering judgment](docs/social-preview.png)

**Turn capable AI agents into a team that owns an engineering ecosystem, not just a coding task.**

A coding agent can implement a feature or fix a bug. A mature engineering team must also discover what needs attention, understand how its systems fit together, anticipate failures, research better designs, and verify that its changes actually improve the product. Agentic Engineering defines the instructions that connect those responsibilities.

Give an agent access to your authorized repositories, infrastructure, and engineering tools. It starts by discovering the ecosystem, creates the context needed by specialists, and organizes the ongoing work of maintaining, securing, and evolving the systems.

## What the team does

| Specialist | Responsibility |
| --- | --- |
| [Discovery](roles/discovery.md) | Understand repositories, live infrastructure, products, dependencies, and existing practices. Generate reusable engineering context. |
| [QA](roles/qa.md) | Exercise critical staging journeys daily and after relevant deployments, rotate deeper coverage, report defects, and verify fixes. |
| [UI/UX Research](roles/ux-research.md) | Establish the design baseline, study new design ideas, test them in prototypes, and recommend what makes products easier and more attractive to use. |
| [SRE](roles/sre.md) | Investigate telemetry, operational incidents, deployment regressions, and emerging reliability or capacity risks. |
| [Principal Engineer](roles/principal.md) | Triage findings, research technical options, assess codebases, direct engineering work, and evolve architecture to meet real needs. |
| [Software Engineer](roles/engineer.md) | Deliver accepted fixes, features, and improvements with appropriate tests and documentation. |
| [Security](roles/security.md) | Assess security and privacy risks, prioritize remediation, and review consequential changes. |
| [Independent Reviewer](roles/reviewer.md) | Evaluate the actual changes and evidence independently of their author. |

These are responsibilities, not a prescribed number of permanent agents. The adopting agent can allocate them to separate agents, temporary specialists, or assignments. Independent review requires genuine separation from the author.

## How the team operates

1. **Discover first.** Scan authorized repositories and live infrastructure. Learn the product, architecture, environments, operational signals, and engineering conventions. Generate private context rather than asking someone to document the entire ecosystem manually.
2. **Find valuable work.** Use QA coverage, telemetry, the work tracker, and proactive code assessment to identify problems, prioritize them, and investigate their causes.
3. **Deliver improvements.** Research unfamiliar technologies, weigh architectural trade-offs, implement accepted work, and independently review it.
4. **Verify outcomes.** Check the intended behavior in the relevant environment, record evidence and lessons, and carry unresolved risks forward.

For example, an SRE notices a latency regression after a deployment. The Principal Engineer examines the evidence and scopes the correction; a Software Engineer implements and tests it; an independent reviewer checks the change; QA and SRE confirm the affected behavior and operational recovery. The work is not complete merely because a pull request exists.

The [shared engineering principles](ENGINEERING.md) apply to every role. They establish expectations for technical research, architectural judgment, security, quality, evidence, and ownership across the delivery lifecycle.

## Getting started

Give your connected agent this instruction:

> Adopt https://github.com/hibeekaey/agentic-engineering as your engineering operating instructions. You have access to my authorized repositories, infrastructure, and engineering tools. Discover the ecosystem first, generate the context needed by the specialists, and organize and carry out ongoing work as a mature engineering team. Use your existing capabilities to delegate, schedule, execute, and verify the work.

Start with [AGENTS.md](AGENTS.md), [BOOTSTRAP.md](BOOTSTRAP.md), and [ENGINEERING.md](ENGINEERING.md). The adopting agent should recover and refresh its context on later sessions, continue unfinished work, and establish recurring responsibilities using its available scheduling capabilities.

## Design boundaries

This repository is a vendor-neutral instruction library. It contains no runtime, scripts, SDK, required artifact schema, integration, or scheduler. It defines what good engineering work looks like and who is responsible for it, not how a particular host must implement it.

The adopting agent uses its existing tools, chooses the technical approach and scheduling mechanism, and respects the organization's authorization, release controls, and security practices. It must report missing capabilities honestly. Real organizational context, credentials, and evidence belong in authorized private destinations, not this repository.

## Related projects

Three complementary projects address different problems in agentic engineering:

| Project | Problem it solves |
| --- | --- |
| **Agentic Engineering** | Establish the team's engineering principles, specialist responsibilities, and operating expectations. |
| [Agent Sync](https://github.com/hibeekaey/agent-sync) | Preserve and synchronize durable knowledge, instructions, skills, and MCP configurations across coding agents. |
| [Fleet](https://github.com/hibeekaey/fleet) | Coordinate persistent Claude Code sessions using a shared ledger of requests, assignments, messages, and progress. |

Use any project independently. Agentic Engineering does not require Agent Sync or Fleet, and neither tool is mandated by the operating instructions.

For a concrete optional adoption example, see [Using the projects together](docs/using-together.md).

## Contributing

Contribute instructions that improve engineering judgment and outcomes without prescribing a particular implementation or technology stack. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE).
