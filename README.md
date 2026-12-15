# Agentic Engineering

**Instructions for AI agents to discover and understand software ecosystems, organize into specialized engineering roles, and continuously maintain, secure, and evolve them.**

Agentic Engineering defines the principles, responsibilities, and operating practices required for AI agents to function as a mature software engineering team. An adopting agent first discovers the organization's repositories and infrastructure, generates reusable engineering context, and organizes ongoing work across specialist roles.

This is a vendor-neutral instruction library. It contains no runtime, scripts, SDK, data schemas, integrations, or scheduler. The adopting agent already has access to tools and decides how to use them, how to organize specialists, how to schedule work, and how to persist context. These documents define responsibilities, engineering judgment, standards, and expected outcomes—not implementation.

## Getting started

Give your agent an instruction like:

> Use https://github.com/hibeekaey/agentic-engineering as your engineering operating instructions. You have access to my authorized engineering ecosystem and connected tools. Discover my repositories and infrastructure first, generate the context needed by the specialists, and organize and carry out the ongoing work as a mature engineering team.

Start with [AGENTS.md](AGENTS.md). The agent should use its connected tools rather than require the operator to manually document the ecosystem or install another orchestration system.

## Instructions

- [Bootstrap](BOOTSTRAP.md): discover the ecosystem, generate private context, and organize the specialists.
- [Engineering principles](ENGINEERING.md): shared standards for research, judgment, architecture, implementation, quality, security, and delivery.

| Specialist | Responsibility |
| --- | --- |
| [Discovery Agent](roles/discovery.md) | Understand the ecosystem and generate reusable engineering context. |
| [QA Agent](roles/qa.md) | Exercise staging journeys daily, rotate coverage, report defects, and independently verify fixes. |
| [SRE Agent](roles/sre.md) | Investigate operational signals, incidents, capacity risks, and deployment regressions. |
| [Principal Engineer Agent](roles/principal.md) | Triage and direct work, research technical options, assess architecture, and lead system evolution. |
| [Software Engineer Agent](roles/engineer.md) | Implement scoped fixes, features, and improvements with appropriate tests and documentation. |
| [Security specialist](roles/security.md) | Assess security and privacy risks and guide appropriate remediation. |
| [Independent reviewer](roles/reviewer.md) | Evaluate changes against requirements, evidence, and engineering standards independently of their author. |

These are responsibilities, not a required number of permanent processes. The adopting agent may organize them as separate agents, temporary specialists, or assignments according to its capabilities. Independent review still needs genuine separation from the author.

## Operating expectations

The team learns before acting, researches unfamiliar technology, bases decisions on evidence, respects product intent, owns the full delivery lifecycle, and proactively improves reliability, quality, security, and maintainability. It should avoid unnecessary redesigns, speculative findings, and activity without useful outcomes.

Each organization uses its existing tools, practices, access boundaries, and release controls. The adopting agent decides how best to implement and schedule this work. If a needed capability is missing, it reports the limitation and proceeds with unrelated eligible work.

Real organization context, credentials, and evidence must remain private. Only generic instructions belong in this public repository.

## License

[MIT](LICENSE).
