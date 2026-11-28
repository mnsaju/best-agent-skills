---
name: observability-and-instrumentation
description: Use when shipping production code or adding logs, metrics, traces, alerts, or any I/O, retry, queue, or cross-service call.
---
# Observability and Instrumentation

1. **Write 2-4 on-call questions first** ("Are payments failing? Which provider? How slow?"). If you can't name the questions, don't instrument yet.
2. **Pick a signal per question:** metrics show *that* something is wrong, traces show *where*, logs show *why*.
3. **Logs:**
   - Write structured JSON with a stable event name, e.g. `{event:"payment_failed", requestId, provider, code}`. Never interpolate strings.
   - Levels: error (an invariant broke, someone acts), warn (degraded but handled), info (a business event), debug (off in prod).
   - Put a correlation ID, accepted or created at the edge, on every log line, span and outbound call. When several entry points share one log, add an entry-point field. Both fields travel through queues and headers.
   - **Never log secrets, tokens or full PII.**
4. **Metrics:**
   - Use RED (rate, errors, duration) on every endpoint and dependency, through OpenTelemetry or Prometheus.
   - Labels come from small fixed sets: route template, status class. Never user IDs, raw URLs or error text.
   - Use histograms and read p50, p95 and p99, never averages.
5. **Traces:** OpenTelemetry auto-instrumentation, plus manual spans around meaningful units with filterable attributes. Propagate context.
6. **Alerts:**
   - Alert on symptoms users feel (error rate, latency against the SLO), not on CPU.
   - Every alert is actionable, has a threshold and duration justified by data, and has one of two severities: page or ticket.
   - Every alert links a runbook: what it means, the first query to run, how to escalate. Update the runbook after each incident.
7. **Verify the telemetry:**
   - Force an error and find it by `requestId`.
   - Check the metric series and labels.
   - Follow one trace end to end.
   - Fire each alert once.

Checklist: `references/shared/observability-checklist.md`. Live incidents go to systematic-debugging, perf tuning to performance-optimization, launch gates: suggest `/best-skills:shipping-and-launch`.
