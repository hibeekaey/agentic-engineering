# Contributing

Keep the framework useful across organizations, application stacks, infrastructure providers, issue/telemetry tools, and coding-agent hosts. Provider-specific behavior belongs in an adapter, with the generic contract preserved.

## Development

The helper uses Python 3.10+ standard-library modules. Run `python3 -m unittest discover -s tests -v`. Keep changes focused and update the schemas, examples, and relevant documentation when a contract changes. Preserve compatibility or document a versioned migration.

Add tests for concrete behavior and failure modes: scope/evidence validation, private workspace boundaries, incomplete readiness, idempotence, and accurate launch state. Avoid tests that merely restate documentation.

## Contributions

Use a branch and PR with a clear explanation of the problem, change, and evidence. Include only synthetic or properly sanitized examples. Never attach company inventories, credentials, customer data, private repository contents, or real infrastructure topology to a public issue or PR.

A new adapter should document its identity/scope checks, pagination, evidence output, failure handling, and implementation status. Distinguish a host-readable procedure from an executable collector. A new worker adapter must return real launch receipts and preserve authority/budget boundaries.

Follow the existing code style and repository conventions. Maintainers decide acceptance and release. Contributions are provided under the project's license.
