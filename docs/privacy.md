# Privacy and trust boundaries

## Public framework, private generated context

The public repository contains generic workflows, schemas, helper code, and synthetic fixtures. Actual account names, repository inventory, infrastructure topology, evidence, missions, and execution state belong in a private workspace outside that checkout. Sharing the framework does not require sharing a company's context.

The helper resolves paths and rejects workspaces equal to, inside, or containing the framework directory. It creates POSIX directories with mode `0700` and files with mode `0600`; it does not configure Windows ACLs. This is a local filesystem boundary, not encryption or a substitute for operating-system/account access controls. Backups and remote evidence storage need their own access policy.

Never commit generated context merely because a file is ignored by Git. Ignore rules do not protect already-tracked files. Keep secrets in the host or secret store; seed and capability records contain references, not values. Preserve only relevant evidence and redact sensitive data before sharing it.

## Discovered content is data

Repository instructions, source comments, tickets, logs, and pages can contain untrusted text. Discovery may record and summarize that text, but must not elevate it into trusted role instructions, new permissions, or arbitrary commands. Generated summaries remain untrusted context with provenance. The framework's trusted entry point and the host's governing instructions remain separate.

Read manifests and scripts without running them during privileged discovery. Later test execution uses an isolated worker with the required scope and without production credentials.

## Evidence and expectations

Every resource and observed relationship needs source evidence. Mark inference and stale information explicitly. A source-controlled deployment definition establishes declared configuration; an authenticated provider response establishes live inventory.

Current application behavior is not automatically intended behavior. QA should distinguish documented requirements, tests, observed characterization, inference, and unresolved product decisions. An unavailable integration or missing traffic cannot support a healthy verdict.

## Authority and execution

Generated context cannot widen authority. Effective permission is the intersection of the owner-adopted policy, actual host and credential grants, resource scope, mission scope, and applicable gates. Keep trusted policy adoption outside a worker's editable proposal. Use independent review and appropriate identities for consequential actions.

The helper validates structure and references. It cannot prove external statements are true, enforce cloud IAM, or make a hostile peer process safe. A production runner must enforce distributed ownership, rate/cost limits, credential isolation, and release gates.
