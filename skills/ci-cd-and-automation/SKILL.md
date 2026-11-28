---
name: ci-cd-and-automation
description: Use when setting up or changing CI/CD pipelines, quality gates, deploys, or debugging CI failures.
---
# CI/CD and Automation

**Gates on every PR and every push to main:** lint, typecheck, unit tests, build, integration, e2e (optional), dependency audit, bundle size. Never skip a gate. Fix the code, don't disable the rule or the test. Flaky tests get fixed, not re-run.

```yaml
# .github/workflows/ci.yml
on: { pull_request: { branches: [main] }, push: { branches: [main] } }
jobs:
  quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-node@v6
        with: { node-version: '22', cache: 'npm' }
      - run: npm ci
      - run: npm run lint
      - run: npx tsc --noEmit
      - run: npm test -- --coverage
      - run: npm run build
      - run: npm audit --audit-level=high
```

- **DB tests:** use a `services: postgres` container with a health-cmd, and take credentials from `secrets`.
- **E2E:** `npx playwright install --with-deps chromium`, then upload the report with `if: failure()`.
- **Secrets:** commit `.env.example`, never `.env`. CI never gets production secrets.
- **Workflow inputs:** pass them through `env:`, never interpolate them into `run:` (shell injection).
- **Deploys:** a preview per PR, auto-deploy to staging, then production, then a 15-minute error watch. Every deploy is reversible (a `workflow_dispatch` rollback job) and risky features sit behind flags.
- **Repo settings:** branch protection, required checks and reviews, no force-push to main. Use Dependabot or Renovate.
- **CI failures:** read the exact error and fix it locally (lint `--fix`, read type errors, use systematic-debugging for test failures), then push.
- **Over 10 minutes:** cache deps (setup-node `cache`), run jobs in parallel, use path filters, shard tests, move slow suites to a schedule, then try bigger runners.
