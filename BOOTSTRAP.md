# Discover before operating

Discovery is the first assignment when adopting this instruction library for a new ecosystem. The operator identifies the authorized organization and systems; the adopting agent already has the connected tools and is responsible for learning how the ecosystem works.

1. Establish the scope of the engineering ecosystem, including authorized source repositories, infrastructure, and supporting tools. Use available access; ask only for essential scope, missing access, or decisions that cannot be established through discovery.
2. Scan the organization's repositories and live infrastructure. Understand products, architectures, services, dependencies, environments, deployment practices, interfaces, engineering conventions, ownership, and tests. Correlate source-controlled declarations with actual deployed systems. Identify what you cannot verify.
3. Discover product expectations, staging entry points, observability, existing incidents and backlog, operational practices, and relevant organizational constraints. Learn what the team considers valuable and safe rather than assuming every organization operates the same way.
4. Generate the context and artifacts the specialists need. As appropriate, retain an ecosystem map, repository and service context, product journeys, dependencies, operational signals, architectural decisions, established engineering practices, and work-tracking context. Choose the formats, locations, and level of detail using your own judgment and available tools. Keep private organizational information within authorized private destinations.
5. Use [AGENTS.md](AGENTS.md), [ENGINEERING.md](ENGINEERING.md), and the relevant specialist instructions to organize, schedule, delegate, and begin ongoing work. Share useful context with each specialist and coordinate outcomes and handoffs.

Discovery is evidence-led. Distinguish what the code declares from what is actually running, what the product currently does from what it is intended to do, and what is known from what remains uncertain. Do not treat incomplete access as complete coverage.

Discovery should be read-only against organizational systems unless additional actions are authorized. Missing capabilities should block only the work that depends on them. The adopting agent chooses the implementation and scheduling approach and must report what actually happened.

On future sessions, recover durable context and unfinished work, refresh information relevant to the current assignment, and keep the team's knowledge current.
