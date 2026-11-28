---
name: performance-optimization
description: Use when there is a perf requirement, a reported or suspected slowdown, or poor Core Web Vitals - measure, fix one bottleneck, re-measure.
---
# Performance Optimization

Never optimize without evidence. Targets (good): LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1.

1. **Measure:** synthetic (Lighthouse, DevTools trace) for reproducibility, plus RUM (`web-vitals`, CrUX) for real users. Backend: query logs, `EXPLAIN ANALYZE`, CPU and heap profiles, traces.
2. **Find the bottleneck:**
   - Slow LCP: images or render-blocking resources.
   - CLS: elements without dimensions, or late content.
   - INP: long main-thread tasks.
   - Slow API: N+1 queries, missing index, unbounded fetch.
   - Every endpoint slow at once: pool exhaustion (find what holds the connections; don't just raise the pool size).
   - Memory growth: leaks or unbounded caches.
3. **Fix only that.** Patterns are in `references/optimization-patterns.md`.
   - Join or include instead of querying per row. Paginate every list with a limit and a stable order. Index only when the query plan justifies it.
   - Cache expensive data that is read often, with every input (tenant, locale, viewer) in the key and a staleness or invalidation rule.
   - Give images `width`, `height`, AVIF or WebP and `srcset`, and `fetchpriority="high"` on the LCP image. Lazy-load the rest.
   - Hoist values that render recreates on every pass, and memoize only after profiling.
   - Split code by route and lazy-load heavy features.
4. **Re-measure** the same way under the same budget, repeating runs to beat the noise. Keep the change only if it moves past the variance with tests green. Neutral, worse, or "faster but a test broke" all mean revert. Log every attempt, reverted ones included, in the PR or `PERF.md`: idea, before and after, verdict, why.
5. **Guard:** a CI budget (bundle size, Lighthouse, using median or trend) and a RUM p75 alert. If a guard fires, take a new baseline first.

Checklist: `references/shared/performance-checklist.md`.
