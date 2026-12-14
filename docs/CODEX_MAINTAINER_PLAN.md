# Codex maintainer-workflow plan

RepoGuard is currently an early-stage project. Codex-assisted workflows described here are planned, not yet deployed.

## Intended use of API credits

If API credits are awarded, the first use would be a narrowly scoped pull-request review workflow:

1. Summarise changed files and identify changes affecting repository checks.
2. Suggest missing tests and documentation updates.
3. Flag likely regressions for a human maintainer to verify.
4. Draft release notes from merged changes.
5. Help triage incoming issues by grouping bug reports, feature requests and questions.

The workflow would use least-privilege GitHub permissions, avoid exposing secrets or private data to prompts, and require human approval before merges, releases or other consequential actions. API usage would be capped and logged.

## Current state

- The CLI and initial unit tests are implemented.
- GitHub Actions runs the unit tests on Python 3.10, 3.11 and 3.12.
- The project has contribution, security and community-guideline documents.
- Codex/API-powered review and triage are not yet implemented.

## Why this is useful

A repository-health tool should itself be maintained transparently. The proposed workflow is intended to reduce repetitive review and release-note work while keeping decisions with the human maintainer.
