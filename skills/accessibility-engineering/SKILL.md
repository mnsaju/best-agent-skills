---
name: accessibility-engineering
description: Audit and fix an existing UI for WCAG 2.2 AA (axe, pa11y, keyboard, screen reader, contrast). Building new UI → frontend-ui-engineering.
---
# Accessibility Engineering

1. **Automated:** `bash "<this-skill-dir>/scripts/audit-a11y.sh" url <url> --json` runs pinned axe and pa11y and fails loudly if either produces no report. Or run them directly: `npx --yes @axe-core/cli@4.13.0 <url> --exit`, `npx --yes pa11y@9.1.1 <url>`. Confirm each violation in the browser before treating it as real.
2. **Manual** (automated checks are only a smoke test):
   - Keyboard: Tab order is visible and logical, Enter/Space activate, Esc closes, arrow keys work, no traps.
   - Screen reader (VoiceOver or NVDA): headings, landmarks, link text, form labels and errors, live-region updates. Name the browser and AT pair you used; mark anything untested as `manual`.
   - Visual: contrast 4.5:1 text, 3:1 large text and UI; 200% zoom; forced colors; reduced motion; visible focus.
3. **Fix:** semantic HTML first (`<button>`, `<label>`, `alt`), ARIA only as a bridge. Re-run both checks.

Done when there are no Critical or Serious axe issues, the manual checks pass, and touch targets meet SC 2.5.8 (24×24 CSS px). Baseline: `references/shared/accessibility-checklist.md`. Deep reviews: `../../agents/accessibility-auditor.md`.
