# Using the projects together

The three projects solve different problems that arise when AI coding agents become part of an ongoing engineering practice.

- [Agentic Engineering](../README.md) describes how the team should operate: discover the ecosystem, specialize, research decisions, deliver work, and verify outcomes.
- [Agent Sync](https://github.com/hibeekaey/agent-sync) makes durable knowledge, instructions, skills, and MCP configurations available to supported agents on a configured machine.
- [Fleet](https://github.com/hibeekaey/fleet) coordinates long-running Claude Code lanes, keeping requests, work items, messages, status, and verdicts in a shared ledger.

They are independent projects. This guide describes one way to combine them; it is not part of the mandatory operating instructions.

## Example: an existing engineering organization

Consider an organization with several repositories, staging applications, production infrastructure, observability, and a work tracker. Its agents already have the appropriate tools and authorization. The operator wants the team to continue maintaining the ecosystem rather than receive a fresh prompt for every issue.

### 1. Establish shared understanding

Point the coordinating agent to [AGENTS.md](../AGENTS.md) and the [bootstrap instructions](../BOOTSTRAP.md). Let it discover the authorized repositories and infrastructure, understand product behavior, and identify its operational and engineering practices. Keep the resulting context in the organization's approved private workspace.

The context should be useful to specialists and future sessions, rather than an indiscriminate copy of everything the agent found.

### 2. Preserve durable knowledge where useful

If agents need to share knowledge and setup on a machine, use Agent Sync. Its [README](https://github.com/hibeekaey/agent-sync#readme) explains the memory synthesis, project instructions, skills, and MCP features.

Use the synchronized global memory for durable knowledge that all recipients are authorized to read. Keep project-specific or organization-specific sensitive context at an appropriate scope. A sync can gather memories from multiple projects into global instructions, and target filtering is not an isolation boundary for those memories. Review the content and provider permissions before semantic synthesis; deterministic synthesis keeps the memory out of the model call.

Agent Sync does not transport memory automatically between machines, provide credentials to workers, or synchronize live conversations. If the coordinator and execution host are on different machines, the operator and adopting agent must arrange approved access to the relevant context on each.

### 3. Coordinate persistent work where useful

If long-running Claude Code sessions are appropriate, install Fleet using its [adoption guide](https://github.com/hibeekaey/fleet/blob/main/docs/ADOPTING.md). The intended deployment uses one execution host for lanes and a coordinator on the same or a separate machine, with a shared ledger.

The coordinator can assign work to lanes according to the specialist responsibilities. Each assignment should include the relevant context, intended outcome, and verification needs. Fleet manages the sessions and records progress and messages; it does not decide engineering priorities, generate discovery artifacts, or create recurring assignments. Source changes travel through source control, not the ledger.

Use Claude Code's native scheduling and delegation capabilities, where available, to arrange recurring work. The coordinator decides whether to reuse a lane, delegate a short-lived assignment, or create a new work item. Give each worker the appropriate tool access and context. Fleet does not synchronize credentials or enforce the engineering role instructions itself.

### 4. Close the engineering loop

An example recurring pattern:

| Role | Example work |
| --- | --- |
| QA | Check critical staging journeys daily; rotate the products and features receiving deeper coverage. |
| SRE | Investigate alerts and deployment signals; raise actionable reliability findings. |
| Principal Engineer | Triage the backlog, research changes, and coordinate accepted engineering work. |
| Software Engineer | Implement and test the selected changes. |
| Security and independent review | Assess consequential changes and validate the evidence independently. |

The coordinator links the findings to existing work, directs implementation and review, and arranges verification. Keep work that is merged, deployed, and verified distinguishable. Respect existing release authority.

When a session resumes, recover the relevant engineering context and the actual state of assignments. A memory file is not proof that an assignment is complete; a ledger verdict is not a substitute for product or operational evidence. Use each source for its intended purpose.

## An example starting prompt

> Read Agentic Engineering's operating instructions and discover my authorized ecosystem. Use the connected tools and the existing private workspace. Where useful, use Agent Sync to preserve appropriate shared knowledge and Fleet to coordinate persistent Claude Code lanes. Arrange recurring work through your available scheduling capabilities. Carry accepted work through independent review and verification, and record evidence, progress, and blockers. Do not install or assume a missing capability merely because a companion project exists.

The agent remains responsible for selecting and using its tools. No specific runtime, synchronization mechanism, or deployment topology is required by Agentic Engineering.

This is an illustrative composition, not an end-to-end integration test or an automated installation procedure.
