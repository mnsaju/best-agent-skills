---
name: frontend-ui-engineering
description: Use when building or changing UI components, pages, layouts, or client state - production-quality, accessible, responsive.
---
# Frontend UI Engineering

- **Verify with the project's own** test, type and lint commands. Don't install tooling just to check your work.
- **Components:** colocate the component, its test, styles and stories. Prefer composition over config props. Keep each one focused (split past ~200 lines). Separate data fetching from presentation.
- **State:** use the simplest thing that works (local, then lifted, then context, then a store). Server data goes in a query cache. Never drill props more than 3 levels deep.
- **Design system:** use its tokens (spacing scale, type scale, semantic colors such as `text-primary`), never raw hex or arbitrary px. Don't skip heading levels.
- **Avoid the AI look:** no default purple or indigo, gradients, `rounded-2xl` everywhere, generic hero sections, lorem ipsum, padding bloat, uniform card grids or heavy shadows. Lay out by content priority.
- **Visual direction** (when the product needs one): study 2-3 reference screens and write a short design contract (the screen's job, primary action, states, responsive rules, patterns to reject). Rebuild in the product's own components. Never copy another product's branding.
- **Accessibility (WCAG 2.1 AA):**
  - Everything works by keyboard, with visible focus. Use real `<button>` and `<a>`.
  - Every control has a label.
  - Move focus into modals and return it when they close. Follow the WAI-ARIA APG for menus, dialogs, tabs and comboboxes.
  - Contrast is at least 4.5:1, and color is never the only signal.
  - Full checklist: `references/shared/accessibility-checklist.md`.
- **States:** handle loading (skeletons), empty (with a next action), error (with retry), success and permission-denied.
- **Responsive:** design mobile-first and check at 320, 768, 1024 and 1440px.
- **Done when:** there are no console errors, it is keyboard- and screen-reader-OK, every state is handled, it matches the design system, and axe is clean.
