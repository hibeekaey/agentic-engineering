# Security and privacy

This project processes engineering context through an agent host. Deploy it with scoped credentials and a private generated workspace. Review `docs/privacy.md` and the host's execution/permission settings.

Do not include sensitive evidence in a public issue. If GitHub private vulnerability reporting is enabled for this repository, use that channel. Otherwise contact the maintainer through a private channel identified on their profile and request a private reporting path before sending details. No private reporting service is configured by these files alone.

Useful reports describe the affected version, prerequisites, reproduction using synthetic data, impact, and suggested mitigation. Do not test another organization's accounts or infrastructure without authorization.

The helper validates artifact structure and protects its intended filesystem boundary; it is not a cloud permission system, sandbox, secret scanner, or proof of an external observation. Production deployments need independent review of IAM, tool execution, private storage, distributed ownership, and release controls.
