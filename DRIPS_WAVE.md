# Drips Wave submission readiness

## Repository

- **Repository:** `Primex-tech-labs/codepilot`
- **Default branch:** `main`
- **License:** MIT
- **Stack:** Python 3.12 / Flask, SQLite (development) or PostgreSQL, Docker

## What this project is (scope)

CodePilot is an AI code-intelligence platform: a Flask service with an AI chat
core, GitHub integration, AI workspaces and project analysis, AI code review,
team collaboration, and (in progress) a plugin/extension system plus read-only
Stellar/Soroban developer tooling.

### In scope for a Wave

- Regression and verification tests for Phases 1-8 (see the open `tests` issues).
- Plugin runtime, capability enforcement, and manifest validation (Phase 8).
- Documenting the read-only Stellar/Soroban scope and non-goals.
- Security hardening: authorization review, secret handling, and SSRF/redirect
  guards.

### Out of scope (non-goals)

- Wallet creation, key custody, or signing on Stellar/Soroban (read-only by design).
- Executing untrusted/remote plugin code without capability enforcement.
- Live write operations against Horizon or Soroban RPC.

## Maintenance evidence

- **CI** (`.github/workflows/ci.yml`): ruff lint, black format check, pytest with
  coverage, and a Docker image build.
- **Security** (`.github/workflows/security.yml`): TruffleHog secret scan,
  dependency review on pull requests, and CodeQL (Python).
- **Dependabot** for pip, Docker, and GitHub Actions.
- **Community files:** `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`,
  issue forms, and a pull-request template.
- **Delivery:** Phases 1-7 are implemented per `README.md`; Phase 8 is tracked on
  its milestone.

## Wave issue plan

Open, scoped work ready for contributors:

- **#42-#48** - Phase 1-7 regression/verification tests (labeled `tests`).
- **#38** - Document read-only Stellar/Soroban scope and non-goals.
- **#39** - Evaluate safe support for remote custom Stellar RPC endpoints.
- **#40** - Design the plugin runtime loading/execution model with capability
  enforcement.
- **#41** - Harden global event authorization semantics.

## Before submitting

- Link this file in the Drips Wave application.
- Keep the Phase 8 milestone labels and issue scope current.
- Add a `CHANGELOG.md` entry when substantial changes land so reviewers can see
  ongoing stewardship.
