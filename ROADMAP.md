# Roadmap

CodePilot is built in phases. Phases 1-7 are implemented; Phase 8 (plugins &
extensions) is in progress and tracked on the **Phase 8 - Plugins & Extensions**
milestone. Open, contributor-ready work lives in the issue tracker.

## Shipped

- **Phase 1 - Application foundation:** app factory, configuration, extensions,
  health checks, and Docker packaging.
- **Phase 2 - Authentication & user management:** registration, login, sessions,
  roles, and production configuration fail-fast.
- **Phase 3 - AI core features:** streaming chat over pluggable LLM providers.
- **Phase 4 - GitHub integration & repository intelligence:** OAuth connection,
  repository browser, issues, and pull requests.
- **Phase 5 - AI workspaces & project intelligence:** workspace CRUD, project
  import, search, and analysis with per-workspace access gates.
- **Phase 6 - Collaboration, AI code review & quality tooling:** AI reviews,
  findings, confidence labels, and review bounds.
- **Phase 7 - Team collaboration:** member lifecycle, invitations, notifications,
  comments, activity/audit, and settings.

## In progress - Phase 8: Plugins & Extensions

- Plugin manifest, compatibility checks, configuration, and audit trail.
- Capability enforcement and a safe plugin runtime/loading model (#40).
- Global event authorization semantics (#41).
- Read-only Stellar/Soroban developer tools, including scope and non-goals (#38)
  and evaluation of remote custom RPC endpoints (#39).

## Next

- Close the Phase 1-8 regression/verification test issues (#42-#48).
- Complete Phase 8 and document plugin authoring end to end.
- Expand test coverage and harden the plugin sandbox.

## Later

- Additional LLM providers and richer workspace analytics.
- Broader Stellar/Soroban read-only tooling, staying within the read-only scope.

See [`DRIPS_WAVE.md`](DRIPS_WAVE.md) for how this maps to Wave contribution work.
