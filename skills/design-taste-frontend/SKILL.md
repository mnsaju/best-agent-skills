---
name: design-taste-frontend
description: >-
  tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level
  of figma.com and x.ai: plain copy in a voice of its own, one system, one section per screen,
  equal edges, real photographs and real product UI (licensed stand-in photographs when the client
  has none; a product render only when the brief asks for 3D), a hero entrance and one or two dealt
  moments on every page, shader effects and scenes only on tech, gaming and software pages, quiet
  micro-interactions, and a checker and finish gate that enforce it in a real browser. Use this
  whenever you build, design, redesign, restyle, polish or review a landing page, company,
  product, shop, cafe, hotel, studio, SaaS, AI, developer-tool or game site, as static HTML/CSS or
  inside an existing React, Next.js, Vue, Svelte, Astro or Tailwind project, or when the user says
  a page looks generic, templated or "AI-made".
hooks:
  Stop:
    - hooks:
        - type: command
          command: 'for f in ${CLAUDE_SKILL_DIR:+"$CLAUDE_SKILL_DIR/scripts/gate.mjs"} ${CLAUDE_PLUGIN_ROOT:+"$CLAUDE_PLUGIN_ROOT/scripts/gate.mjs" "$CLAUDE_PLUGIN_ROOT/skills/design-taste-frontend/scripts/gate.mjs"} ${CLAUDE_PROJECT_DIR:+"$CLAUDE_PROJECT_DIR/.claude/skills/design-taste-frontend/scripts/gate.mjs" "$CLAUDE_PROJECT_DIR/.agents/skills/design-taste-frontend/scripts/gate.mjs"} ${HOME:+"$HOME/.claude/skills/design-taste-frontend/scripts/gate.mjs" "$HOME/.agents/skills/design-taste-frontend/scripts/gate.mjs"}; do if [ -f "$f" ]; then exec node "$f" --hook claude; fi; done; if [ -d .taste-skill ]; then printf "%s gate.mjs not found; CLAUDE_PLUGIN_ROOT=%s CLAUDE_PROJECT_DIR=%s HOME=%s\n" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "${CLAUDE_PLUGIN_ROOT-}" "${CLAUDE_PROJECT_DIR-}" "${HOME-}" > .taste-skill/gate-hook-missing.txt 2>/dev/null; fi; for d in .taste-skill */.taste-skill; do if [ -f "$d/build.json" ]; then echo "tasteskill gate: gate.mjs not found (CLAUDE_PLUGIN_ROOT=${CLAUDE_PLUGIN_ROOT-}); the build in $d is not checked" >&2; break; fi; done; exit 0'
          timeout: 600
---
# tasteskill 2.5
Professional company site at figma.com / x.ai level (`layout-v4.md` §1). `<skill>` = this folder. Needs Node 22+, Chrome/Edge/Chromium.

## House rules (override all)
1. No caption under any visual; licence credits in one footer line.
2. Every visual renders at 1440, 1024, 768, 390.
3. One section per screen: hero alone; each section 1–2 screens at 1440x900 (`photo-chapters`: 3–4).
4. Equal left/right content edges.
5. Hover micro-animations via the motion layer (never strip). No tilt, carousels, timed tabs. Hero `data-enter` once; 1 dealt moment (2 on long pages).
6. Real photographs where they fit.
7. Real full-colour icons; small diagram cards.
8. Shader effects and scenes only on technical trades (tech, AI, dev tools, gaming, fintech, hardware); never on cafes/shops.
9. Addresses: street + district only; no house number, postcode, coordinates, register/VAT, real-format phone; contacts on `.example`.

## 1. Kind
Declare on `<html data-type>` + `<meta name="page-type">` (same), `<meta name="site-kind">`; place adds `<meta name="page-kind" content="place">`.

| Brief | page type | site-kind | kind |
|---|---|---|---|
| App, SaaS, AI, dev tool, fintech | software | software | software |
| Game | software | gaming | gaming |
| Hardware/tech device | product | tech | tech |
| Other physical product | product | other | product |
| Hired people (clinic, agency, trade) | service | other | service |
| People visit (cafe, shop, hotel, gym) | place | other | place |

A maker that opens its door is a place. Effects, scenes, loops, counts, CSS grounds, dark pages: tech only.

## 2. Plan by kind (`references/sections.md`)
- **Place:** photos lead (12–20 full, 8–12 compact); hero photo; visit block on screen 2; offer and place in different compositions; one type moment; no effects/loops/diagrams.
- **Product/service:** photos lead; no client photos → stand-ins via `photos.mjs search` (listed in report); render only if brief asks for 3D. Product big, a new picture each section, every promise pictured, no fact twice.
- **Tech:** client's real subject at true size. Software: own UI as live HTML in one `app-frame`. Game: name in h1, world as key art. 60–80 words/screen. One effect, 1–2 moments, ≤4 WebGL contexts.
- One object leads hero + ≤2 sections. Client assets get finished slots (`sections-library.md`, client-slots).

## 3. Assets
Read `copy.md`, `copy-voice.md`, `system.md`, `layout-v4.md`, `sections.md` before the first page; then the reference for each asset family used: system, motion, cards, photos, icons, diagrams, backgrounds, effects-usage, effects-creative, effects-objects, moments, scenes, perf.

## 4. Run
0. **Stack:** empty folder → copy `<skill>/assets` to `assets`, start from `assets/starter.html`. Existing project → its stack, kit in `public/assets`. Next.js → static export, check with `--root out`.
1. **Brief:** kind, what's sold, buyer, one main action, real material. Arm the gate first:
   `node <skill>/scripts/gate.mjs --start index.html --kind <kind> --category "<sold>" --primary "<action>"` (framework: dev URL or `--start dist/index.html --root dist`).
2. **Copy first** (`copy-voice.md`, `copy-registers.md`, `copy-moves.md`, `copy.md`): h1 names category + buyer/place; one hard fact on screen 1; noun in every heading; buttons verb+object. Invent nothing except a searched brand name (`names.json`) and place hours/prices marked `data-assumed`.
3. **Plan as screens:** line 1 kind; line 2 the deal + why the palette fits; then per section: id, idea, picture, kind, screens, moments.
4. **Deal, never choose** (run from project folder):
   ```bash
   node <skill>/assets/layout/deal.mjs --type <page type> --has <photo,ui,film,object,setting> --history .taste-skill/layout-history.json
   node <skill>/scripts/start.mjs deal --page <kind> --trade <trade> --history .taste-skill/history.json
   node <skill>/scripts/start.mjs css --page <kind> --palette <id> --type <id> --radius soft --history .taste-skill/history.json
   node <skill>/scripts/moments.mjs pick --page <kind> --count 1|2 --fits section,statement --photo --history .taste-skill/history.json
   ```
   Client colours → `start.mjs brand`. Nav/footer/close/rhythm/buttons/mark lists: `sections.md` §2–4. Take the first palette and pairing; never violet. Keep `:root` as printed.
5. **Build** in `starter.html`: set `<html lang data-type data-radius data-buttons data-motion>`, metas, head (`system.md`). Copy only the hero section from `assets/layout/hero-<id>.html`. Each section `main > section` with one `.wrap`, h2 first. System classes only; page CSS only where a reference allows. UI from `assets/ui/<name>/fragment.html`, rewritten for the client. Mount effects/moments exactly per reference. Then `icons.mjs scan index.html --out assets/icons --colour`, `photos.mjs credits`, `shoot.mjs` → `share.jpg`.
6. **Check** (skill scripts only, one at a time, foreground, `--profile .taste-skill/chrome-check`):
   ```bash
   node <skill>/scripts/copy-lint.mjs index.html --kind <kind>
   node <skill>/scripts/consistency.mjs index.html --widths 1440,1024,820,768,390 --profile <dir> --page <kind>
   node <skill>/assets/layout/check.mjs --url index.html --profile <dir> --sizes 1440x900,1024x768,820x1180,768x1024,390x844
   node <skill>/scripts/shoot.mjs --url index.html --w 1440 --out shots/1440.png --profile <dir>
   node <skill>/scripts/perf.mjs index.html --profile <dir>
   node <skill>/scripts/gate.mjs index.html
   ```
   Fix every FAIL; read screenshots. Gate until `GATE: PASS`/`OPEN`, ≤3 rounds. User says stop/ship → `gate.mjs --done "<what they said>"`. `SETUP` → arm and rerun; `ERROR`/`OFF` → report, don't rerun. False FAIL → waive in `.taste-skill/waivers.json` with reason (`gate.md`); never game checks or edit kit files.
7. **Report:** `GATE:` line first, waivers, open FAILs, kind, deal, voice card, check results, unchecked items, assumed facts, stand-ins and client slots to supply.

## Never
Scroll fade-ins, parallax text, scroll-jacking; stock photos passed off as the client's; fake logos, reviews, quotes, figures; violet/lavender; copying a reference site; editing `assets/` or `scripts/` to clear a check.
