---
name: brainstorming
description: Use before building a new feature, component or behavior change - turn the idea into an approved design. For questioning the user about intent only, see interview-me.
---
# Brainstorming

If the request already says everything that matters, just do it and say what you did. Otherwise, find out what they want and why before you build.

**Look first:** read the code and context they referenced until you know how it works today and what the change touches. Never ask what the project already answers, and never reopen settled decisions.

**First message:**
- *If they gave a spec or a detailed ask* (about 200 words): echo it back (what, who, why), add what you found (current state, conflicts, a cheaper path), and invite corrections.
  - If the why is missing, ask one open question.
  - Otherwise ask about the open choice that would most change what gets built, with options, trade-offs and your pick.
  - If nothing is open, propose the short design and ask for approval.
- *If they didn't:* ask one open question about the biggest unknown, and say what the answer changes.
- If they didn't ask to brainstorm, end with "Or if you'd rather I just dive in, say so." If they take it, state your platform and stack choice in one line and proceed.

**Conversation:**
- Ask only when the answer changes what gets built. Otherwise state your call as a proposal they can correct.
- One question at a time, in plain words in their vocabulary, Socratic and specific to their project.
- Ask open questions until you know the why, then offer concrete options with trade-offs and your pick.
- Make the process calls yourself. Read whether they want to choose the "how": if they talk outcomes, you choose and state it.
- Ground to cover (don't read it out): what it is, why now, success, goals, non-goals and anti-goals, prior art, current state, details they care about.
- Do recon (code, files, web) and report what you found.
- Play back each understood part in 200-300 words, marking what they said versus what you proposed. Ask what's wrong or missing.
- Sketch visuals in text. When the look is theirs to decide, offer the visual companion in a message of its own, once ("Want me to open a browser tab with some mockups?"). If they accept, read `visual-companion.md`.
- Offer throwaway spikes when they'd teach faster. Spikes skip tests and the plan.

**Approaches:** in a message of its own, lay out 2-3 real options with trade-offs and your recommendation, and let them pick. If only one makes sense, say why.

**Design doc:** size it. A small change gets a short doc. A project gets the full doc: intent and why; goals, non-goals and anti-goals; constraints; the approaches considered and the one picked; their decided "how"; what's left to the builder. Put it at `docs/specs/YYYY-MM-DD-<topic>-design.md` and commit it. For a project, run a **builder check**: dispatch a subagent with `builder-check-prompt.md`. Answer what's already covered, settle the minor items yourself (marked as your calls), and bring their items in one message.

<HARD-GATE>
Nothing gets built (code, scaffolding, installs, implementation skills) until they approve the design doc. Exceptions: they opted out of questions, or they approved a throwaway spike. After approval, invoke best-skills:writing-plans and nothing else.
</HARD-GATE>
