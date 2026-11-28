---
name: security-audit
description: Security guidance and vulnerability review for codebases, APIs, services, CLIs, libraries and daemons. Full audit workflow only on explicit audit/pen-test/comprehensive-review or report requests.
disable-model-invocation: true
---
# Security Audit

**Mode:** default = guidance or focused review. Full audit only when explicitly asked (audit, pen test, full/end-to-end review, report). Unclear → ask.

## Safety (always)
Sandbox only: no network, allowlisted env, target read-only, resource limits, dummy secrets. Never probe deployed systems.

## Principles
- A finding = a crossed trust boundary + a concrete result. No boundary, no finding.
- Evidence is bounded and local (code paths, local PoC). Respect source visibility.
- Only `confirmed` records get a severity:
  - critical: unauth RCE, full data-store access, arbitrary account takeover
  - high: full defeat of an explicit control
  - medium: limited blast radius; then low, informational
- Each finding proposes the smallest source fix.

## Full audit
Output `~/security-audit-skill/<repo-name>/run-<N>` (check prior runs; reuse their ledger). Only the parent writes `run-metadata.json`, `architecture.md`, `coverage-ledger.json`, `findings.json`, `REPORT.md`, `FINDINGS-DETAIL.md`, `NEEDS-VALIDATION.md`. Each agent writes only `agents/<id>/{scratch,artifacts}`; the parent promotes artifacts race-safely (HUNTING.md, VALIDATION-AND-REPORTING.md).

Profiles quick / standard / deep within a cost budget; reserve budget for critics and validation first.

1. Recon → `RECONNAISSANCE.md`: architecture, entry points, trust boundaries.
2. Hunting waves → `HUNTING.md`, with the companion doc per surface.
3. Validation → `VALIDATION-AND-REPORTING.md`; unproven → `NEEDS-VALIDATION.md`.
4. `findings.json` must pass `report-schema.json`, `node validate-findings.cjs`, `node validate-coverage-ledger.cjs`.
5. Independent verification of each confirmed finding.
6. Write the reports.

Stop only in one of two terminal states: (a) all reports written and both validators pass, or (b) `run_status: "incomplete"` recorded with its exact reason and the gap disclosed in the report. Never stop mid-phase.

## Anti-patterns
Checklist deviations as vulns; defense-in-depth advice with no reachable boundary violation; live/shared-env testing; guessing provider/proxy/deployment behavior not in source; same-principal or self-impact as cross-boundary; overstating the observed effect; prose-only hunter results; re-reporting carried prior confirmed records; severity on `needs_validation`; reporting before verification or prose disagreeing with JSON.

## Companion docs
AI-AND-LLM, ATTACK-CLASSES, CLIENT-SIDE, CLOUD-AND-DEPLOYMENT, DATA-ISOLATION-AND-LIFECYCLE, DESKTOP-MOBILE-AND-LOCAL-IPC, MEMORY-SAFETY-AND-BINARY, PROTOCOLS-RPC-AND-MESSAGING, RESOURCE-EXHAUSTION-AND-AVAILABILITY, SUPPLY-CHAIN-AND-RELEASE, WEB-PROTOCOL-AND-AUTH (`.md`).
