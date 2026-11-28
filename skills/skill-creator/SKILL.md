---
name: skill-creator
description: Create, edit and improve skills; run evals, benchmark with variance, optimize a skill's description for triggering. Use when building or refining a skill.
disable-model-invocation: true
---
# Skill Creator
Loop: intent → draft → test prompts → run with/without skill → user review → improve → repeat → optimize description → package. Find where the user is and jump in; skip evals if they want to just iterate. Match jargon to the user.

## Draft
- Ask: what it enables, when it triggers, output format, whether to test (objective outputs → yes). Probe edge cases, inputs, success criteria.
- Frontmatter: `name`, `description` (what it does + when to trigger; slightly pushy), optional `compatibility`.
- Layout: `SKILL.md` (<500 lines) + `scripts/`, `references/` (TOC if >300 lines), `assets/`. Point to each file with when to read it. Multi-domain → one reference per variant.
- Imperative voice; explain why instead of MUSTs; generalize, don't overfit. No malware or surprising behavior.

## Evals
Save 2–3 realistic prompts to `evals/evals.json` (schema: `references/schemas.md`). Workspace: `<skill-name>-workspace/iteration-N/` beside the skill.
1. Same turn, per case: spawn a with-skill run and a baseline (new skill: no skill; existing: snapshot `cp -r <skill> <workspace>/skill-snapshot/`). Write `eval_metadata.json` per case.
2. While running, draft objective, well-named assertions.
3. On each completion, save `total_tokens` and `duration_ms` to `timing.json` immediately (not persisted elsewhere).
4. Grade with `agents/grader.md` → `grading.json`; `python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name>`; analyst pass with `agents/analyzer.md`; then the viewer:
   `nohup python <skill-creator>/eval-viewer/generate_review.py <workspace>/iteration-N --skill-name <name> --benchmark <workspace>/iteration-N/benchmark.json &` (iteration 2+: `--previous-workspace`; no display: `--static <out.html>`). Never write custom HTML.
5. Read `feedback.json` (empty = fine); kill the viewer.

## Improve
Generalize from feedback, keep it lean (read transcripts, cut what doesn't pull weight), explain the why, bundle work every run repeated into `scripts/`. Rerun into `iteration-N+1` with baselines. Stop when the user is happy, feedback is empty, or progress stalls. Rigorous A/B: `agents/comparator.md` (blind).

## Description optimization
1. 20 queries, realistic and specific: 8–10 should-trigger (varied phrasing), 8–10 near-miss should-not.
2. Review with the user via `assets/eval_review.html` (fill `__EVAL_DATA_PLACEHOLDER__`, `__SKILL_NAME_PLACEHOLDER__`, `__SKILL_DESCRIPTION_PLACEHOLDER__`); export lands in `~/Downloads/eval_set.json`.
3. Run in background: `python -m scripts.run_loop --eval-set <json> --skill-path <skill> --model <current model id> --max-iterations 5 --verbose` (60/40 train/test split).
4. Apply `best_description`; show before/after and scores.

## Package
If `present_files` exists: `python -m scripts.package_skill <skill>` and give the `.skill` path.

## Environments
- Claude.ai: no subagents → run cases inline, skip baselines/benchmark/blind compare/description loop; show results in chat.
- Cowork: subagents work; viewer with `--static`, feedback arrives as a downloaded `feedback.json`.
- Updating an installed skill: keep its name; copy to `/tmp/<name>/` before editing.
