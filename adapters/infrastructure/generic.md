# Generic infrastructure discovery

An infrastructure adapter declares the provider, authorized account/project/cluster boundaries, read capabilities, resource kinds, and coverage limitations. It may use a native connector, MCP tool, provider API, or scoped CLI.

Confirm actual identity and scope, then enumerate relevant compute/runtime, database, queue, networking, deployment, and service metadata. Follow provider pagination. Record resource identifiers, environment labels, deployment/version references, observation time, and permission failures. Minimize sensitive configuration and avoid secrets or customer payloads.

Normalize results into resources, relationships, evidence, and per-scope coverage. Keep identities qualified by provider and account. Correlation with source requires evidence; a similarly named workload is not sufficient proof.

Read infrastructure-as-code separately to understand declared intent. If live access is unavailable, report that fact and preserve declared-only context. Do not label a source-only review an infrastructure scan of what is running.

The framework does not bundle cloud-provider SDK collectors. A new concrete adapter should include a reproducible read procedure, scope enforcement, pagination behavior, normalized examples, and tests for relevant failure modes before claiming executable collector support.
