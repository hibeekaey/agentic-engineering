# Coding-agent host entry points

The common entry is root `AGENTS.md`, followed by `BOOTSTRAP.md`. Explicitly instruct any capable host to read them when automatic discovery is absent. Verify which documents were loaded and which capabilities are actually available.

- Codex documents `AGENTS.md` discovery with project/global scope and repository boundaries.
- Claude Code supports `AGENTS.md` under documented conditions. The included `CLAUDE.md` uses the documented `@AGENTS.md` import bridge.
- Copilot instruction support varies by surface. The included `.github/copilot-instructions.md` directs an explicit read of the common entry.
- A Cursor-compatible editor rule is included under `.cursor/rules/`. Verify your installed editor/terminal surface; rule loading is not identical everywhere.

These are entry adapters, not separate policy copies. Agent/model selection is left to the host. Multi-agent dispatch is optional and must be verified separately from file-reading support.

References: [Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Claude memory and imports](https://code.claude.com/docs/en/memory), [Copilot support](https://docs.github.com/en/copilot/reference/custom-instructions-support), [Cursor rules](https://cursor.com/docs/context/rules), [MCP architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture).
