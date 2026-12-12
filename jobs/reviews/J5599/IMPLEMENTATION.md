# J5599 — Cursor hook installer repair

The installer now leaves the managed dispatcher in place and installs the studio guard at its verified original pre-push target. Relative targets resolve from the checkout, matching Git's non-bare pre-push working directory. Absolute targets are also supported. The dispatcher itself, its symlink and its other hooks remain unchanged.

Before writing hook files or identity configuration, the installer checks the routing contract and refuses empty, multiline, missing, recursive, unknown or conflicting destinations. An existing original hook is retained and receives the same arguments and buffered ref input after the identity guard succeeds. Its failure status is preserved. Repeated installation does not accumulate wrappers or backups.

Validation:

- Identity and installer suite: 37 checks passed (including fixture smoke checks).
- Installer coverage includes relative/symlink and absolute/regular dispatchers, before-and-after input/argument comparison for original and Cursor hooks, a real disallowed-identity push refused before downstream hooks, ordinary repository hook chaining and failure propagation, fresh installation, idempotence and unchanged files/configuration on malformed routing.
- Email ratchet and private-network checks passed; staged whitespace check passed.
- Reviewed the complete small diff for private machine paths, addresses and secrets; none added.

This is a code review handoff, not deployment or rollout PASS. No live installer rerun, change to the manually guarded deployment, J5587 approval, YouTube action or spend was performed. The assigned job remains parked for elected Chief review before deployment.
