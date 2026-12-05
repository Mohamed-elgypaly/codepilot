# Drips Wave submission readiness — CodePilot

CodePilot is an AI code-intelligence platform. For Stellar/Soroban, it is
**read-only tooling**: it indexes and reasons about repositories locally and
deliberately never writes to GitHub.

**Readiness in one line:** ready to submit. Public-repo checklist complete,
deterministic tests in CI, and a curated set of unassigned `Stellar Wave` issues
scoped to the read-only Stellar/Soroban use case.

## Why this fits the Drip / Stellar Wave maintainer program

- **Useful, bounded surface.** Contributors can improve the read-only indexing
  and analysis paths without touching GitHub write scopes.
- **Deterministic by default.** The offline `static` provider makes CI and local
  runs hermetic — no API keys required.
- **Small, reviewable issues.** Each Wave issue is self-contained with clear
  acceptance criteria.

## What is already in place

- README, LICENSE, SECURITY, CODE_OF_CONDUCT, CONTRIBUTING, ROADMAP, CHANGELOG,
  CODEOWNERS, `.editorconfig`, `.gitignore`, Dependabot, CI/security workflows.
- Bug/feature issue templates and a PR template.
- Alembic migrations with a round-trip test (`tests/test_migrations.py`).
- Phase-labelled backlog and a `Stellar Wave` label.

## Gaps (and how this plan closes them)

- **Wave label applied** — the `Stellar Wave` label now tags the curated issues
  below (it existed but was unaligned).
- **Repository topics** — set to Stellar/Soroban/AI/code-intelligence terms.
- **Contributor pointers** — README "Wave contributors: start here" block.

## Wave issue plan

Curated issues labelled `Stellar Wave`:

- **Good first issue**
  - [#42](https://github.com/Primex-tech-labs/codepilot/issues/42) — Add
    clean-database startup verification to CI (`phase-1`, tests)
  - [#44](https://github.com/Primex-tech-labs/codepilot/issues/44) — Add offline
    mock-provider smoke coverage (`phase-3`, tests)
- **Stellar/Soroban scope**
  - [#38](https://github.com/Primex-tech-labs/codepilot/issues/38) — Document
    read-only Stellar/Soroban scope and non-goals
  - [#39](https://github.com/Primex-tech-labs/codepilot/issues/39) — Evaluate
    safe support for remote custom Stellar RPC endpoints
- **Security**
  - [#45](https://github.com/Primex-tech-labs/codepilot/issues/45) — GitHub
    token-at-rest and redirect-safety regression tests

Phase 8 plugin work (#40, #41) remains open but is outside the active Wave set
until the capability model lands.

## Maintainer commitments

- New issues triaged and labelled within **2 business days**.
- Pull requests get a first review within **3 business days**.
- Every Wave issue carries acceptance criteria and a verification command (`pytest`
  target or CI job).
- One issue per pull request; assign yourself before starting.

## Before submitting

- Confirm the `Stellar Wave` label is applied to the issues above.
- Confirm CI is green on `main` (including the migration round-trip test).
- Confirm repository topics are set.
