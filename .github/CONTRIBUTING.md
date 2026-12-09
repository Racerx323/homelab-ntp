# Contributing to Homelab NTP

Use the [issue chooser](https://github.com/Racerx323/homelab-ntp/issues/new/choose)
to report a bug, correct a guide, propose a feature, or ask a question.
For a security issue, use the [private reporting channels](SECURITY.md).

## Where changes belong

- Keep server configuration, build scripts, and operating procedures in
  [ntpsec](../ntpsec/README.md). Put Windows client configuration and
  PowerShell changes under [client](../client/README.md).
- Host inventory and base OS maintenance belong in `homelab-server-configs`.
  Munin belongs in `homelab-monitoring-observability`, DNS records in
  `homelab-dns`, network policy in `homelab-network`, and architecture
  diagrams in `homelab-docs`.
- Follow the [repository instructions](../AGENTS.md) for build inputs,
  validation, and recovery. Update the guide that owns a procedure when its
  steps change.

## Submit a change

1. Fork the repository and create a branch from `main`. For a substantial
   change, describe the problem in an issue so the maintainer can review the approach.
2. For documentation, check the changed Markdown and follow its links.
   Run `git diff --check`. For server changes, run the applicable offline tests.
   The [validation workflow](workflows/validation.yml) lists the pinned sibling
   checkouts and the commands used in CI. Run repository-wide
   `pre-commit run --all-files` for changes spanning executable components.
3. Open a pull request against `main` with a title beginning `[homelab-ntp]`.
   Include the checks you ran and any limits on what they establish. Identify
   Windows or hardware behavior that still needs an operator check.
4. Share only sanitized excerpts. Keep credentials, raw captures, recovery
   material, and private execution receipts out of issues, commits, and PRs.

Fleet contact and changes require explicit operator approval for the named
targets and outcome. A pull request and its CI results cover repository work.
