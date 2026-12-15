# Getting started

## 1. Open the framework in a capable coding-agent host

Read `AGENTS.md`. The common entry works through an explicit instruction even when the host does not automatically load that filename. Optional host adapters are documented in `adapters/hosts.md`.

## 2. Supply scope and access

Give the Discovery Agent the organization/repositories and infrastructure accounts/projects/clusters it may inspect. Add optional telemetry, issue, and staging scopes. Connect scoped credentials through the host's normal mechanism. Do not paste tokens into prompts or seed files.

The agent prepares the minimal seed from these inputs. It must not ask you to manually enumerate services, dependencies, deployment mappings, or repository commands that it can discover. Product intent and material business decisions may still need an explicit source.

## 3. Choose a private workspace

Use a dedicated path outside the framework checkout, for example a sibling directory. The helper refuses the framework directory, its descendants, and an ancestor containing it. Actual organization data must never become part of the public repository's examples or tests.

Let the agent generate the seed from your instruction, or adapt `examples/seed.json` in a separate private input directory. The helper's `init` command creates a new workspace and copies the seed into it, so its workspace target must not already exist. The example uses synthetic scopes and is not a connection configuration. Real locators must name authorized targets; providers interpret locators according to their adapter.

## 4. Run bootstrap

Ask the agent to execute `BOOTSTRAP.md`. It should first enumerate repositories and infrastructure, then inspect relevant source/deployment definitions, correlate the results, and generate context. Each observed fact should retain evidence and time; inaccessible scopes remain explicit.

When Python is available, use `scripts/workspace.py` to initialize and assemble the normalized bundle. It requires Python 3.10+ and no third-party runtime dependencies. The host performs live reads; the helper does not.

## 5. Start eligible specialists

For automatic read-only launches, the seed must set `launch.auto_start` to true, the authority must include `specialists.launch_read_only`, readiness must be supported by evidence, required capabilities must be available, and the host must provide actual worker dispatch. The synthetic example always suppresses automatic launch.

The host consumes `dispatch-plan.json`, starts each eligible mission within its concurrency limit, and records returned receipts. Missing capabilities leave precise blockers. No dispatch facility means prepared missions, not fabricated sessions.

## First useful acceptance test

A fresh workspace with only the seed should produce a verified repository/infrastructure map, context artifacts, four readiness decisions, and at least one executable specialist assessment when the necessary tools and evidence exist. A second host should resume from those artifacts without the original conversation.

Keep the first operation scoped. Expand by adding authorized targets and adapters, not by giving a worker an unrestricted credential.
