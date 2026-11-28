---
name: shipping-and-launch
description: Use before deploying to production - pre-launch checklist, flags, staged rollout, monitoring, rollback plan.
disable-model-invocation: true
---
# Shipping and Launch

**Pre-launch**
- Clear `references/shared/definition-of-done.md` first.
- Code is green (tests, build, lint, types), reviewed, and free of debug logs.
- Security: no secrets, the dependency audit has no high or critical issues, inputs are validated, authz holds, headers are set, auth is rate-limited, CORS isn't `*`.
- Perf (good Core Web Vitals, no N+1, indexes, caching) and a11y are checked.
- Env vars, migrations, DNS and TLS, logging and a health endpoint are ready. Docs and changelog are updated.
- Detailed checklists: `references/shared/{security,performance,accessibility}-checklist.md`.

**Flags:** deploy with the flag OFF, then turn it on for the team, then canary to 5%, then 25, 50 and 100%. Each flag has an owner and an expiry and is removed within 2 weeks of reaching 100%. Never nest flags. CI tests both states.

**Rollout:** run staging and a smoke test, deploy, then check health and errors. Wait 24-48h at canary.

| Metric | Advance | Hold | Roll back |
|---|---|---|---|
| Error rate | ≤ +10% | +10-100% | > 2x |
| P95 latency | ≤ +20% | +20-50% | > +50% |
| New client JS errors | none | < 0.1% of sessions | > 0.1% |
| Business metric | flat or up | down < 5% | down > 5% |

Also roll back on data-integrity or security problems. A high error-budget burn rate during canary means hold.

**Error budget:** above 20% left, ship normally. From 0 to 20%, roll out slowly and avoid risky changes. At zero, freeze feature work.

**Rollback plan, written before deploy:** the trigger thresholds, the steps (disable the flag, or `git revert` and redeploy), the migration rollback command, and how long each step takes.

**First hour after launch:** health returns 200, there are no new error types, latency is flat, the critical flow works, logs are flowing, and rollback is ready. Alert setup: see `observability-and-instrumentation`.
