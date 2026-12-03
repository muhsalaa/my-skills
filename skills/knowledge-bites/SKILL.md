---
name: knowledge-bites
description: Build and discuss interactive HTML knowledge-bite card decks (6-20 cards) that teach technical topics, architectures, papers, or books step-by-step from the user's verified prior knowledge, complete with Pele.run Mermaid diagrams and primary-source citations on every card. Use whenever the user asks to create knowledge bites, make a learning card deck, explain a concept/book/language in cards, or discuss an existing deck in decks/.
---

# Knowledge Bites

Turn any technical concept, system, paper, or book into a progressive deck of self-contained HTML cards (`6–20` cards, small digestible chunks) anchored to what the user already knows, with a live [Pele.run](https://pele.run/) diagram and specific citations on every card.

All HTML, CSS (Dose Daylight standard), and JSON/Markdown templates live in [TEMPLATES.md](TEMPLATES.md). Read [TEMPLATES.md](TEMPLATES.md) before writing or updating any files under `decks/`.

Every word the reader sees follows [READABILITY-RULES.md](READABILITY-RULES.md): plain language with a measured Flesch target. Keep the precise term, cut the syntax cost. Read it before you write card prose.

## Workspace Layout

```text
decks/
├── index.html          # visual dashboard of all decks in this workspace
├── index.json          # machine-readable catalog of decks, prerequisites, and card lists
└── <topic-slug>/
    ├── index.html      # interactive Dose Daylight + Pele.run card deck (Card & Scroll views)
    └── notes.md        # concept outline, prerequisite audit, citations, and Q&A discussion log
```

Check `decks/index.json` (never check if the workspace directory is empty). If `decks/index.json` does not exist, create `decks/`, `decks/index.json`, and `decks/index.html` using [TEMPLATES.md](TEMPLATES.md).

## Mode Detection

1. **Create Mode** — User asks to learn a topic, create a deck, make knowledge bites, or summarize a book/system into cards.
2. **Discuss Mode** — User asks a question about an existing deck, points to `decks/<slug>`, or starts a new session asking to discuss a topic.

---

## Mode 1: Create a Deck

### Step 1 — Pass 1 Scan (Quick Topic & Prerequisite Map)
Run 1–2 focused web searches to identify the topic's core mechanism and the 3–5 foundational prerequisites required to understand it (e.g., for `Effect.ts`: TypeScript generics, union types, async/Promise pitfalls; for `AI Evals`: benchmark datasets, frontier vs open weights, judge models).

### Step 2 — Prerequisite Interview (Diagnostic Only)
Validate the user's prior knowledge before deep research:
- **One question at a time.** Never batch questions. Cap at **3–5 questions** total.
- **Ask and validate, never teach in chat.** Ask a concrete check question for each prerequisite.
  - If the user's answer is accurate: mark prerequisite `verified` and move to the next branch.
  - If the user's answer is partial or shaky: ask **one** follow-up probe to pinpoint the exact boundary of their understanding, mark it as a `gap`, and move on. Do not lecture in chat—the deck will teach the gap.

### Step 3 — Pass 2 Deep Research (Citation-Backed)
Run targeted web searches scoped to the user's actual starting point and gaps. Gather primary or high-trust sources:
- **Technical topics**: official documentation URLs + section titles, RFCs/specs, papers, or authoritative engineering write-ups.
- **Books**: chapter/part attribution + reputable study guide, primary talk, or author article URLs.
Every card must cite at least one concrete source.

### Step 4 — Deck Plan Recap Gate
Before generating HTML, present a concise recap and wait for confirmation:

```text
── Confirmed priors (skipped) ──
  ✓ <prerequisite> — <1-line note>

── Gaps to bridge first ──
  ◆ <prerequisite gap> — covered in Cards 1..K

── Proposed Deck: <Title> (<N> cards, 6–20 range) ──
  01. <Card title> — <1-line bite + diagram type>
  02. <Card title> — <1-line bite + diagram type>
  ...
  <N>. Mental Model Synthesis & Self-Check Quiz

Generate this deck, or adjust any cards?
```

### Step 5 — Generate Files & Open Browser
Once confirmed, read [TEMPLATES.md](TEMPLATES.md) and write:
1. `decks/<topic-slug>/index.html` — Dose Daylight card deck (`6–20` cards).
   - **Card rules**: max `70–110` words of prose per card, progressive step-by-step buildup, 1 core takeaway box, 1 live Pele.run Mermaid diagram (`data-mermaid="..."`), and specific clickable citations in the footer.
   - **Card voice**: [READABILITY-RULES.md](READABILITY-RULES.md). Flesch 55–70 per card, 28-word sentence ceiling, subject and verb early, one idea per sentence, one term per concept, no `e.g.` / `i.e.` / `etc.`
   - **Diagram layout**: use split `.ds-grid` for vertical/compact diagrams (`flowchart TB`, `sequenceDiagram`, `stateDiagram-v2`, `classDiagram`) and `.ds-grid.is-stacked` for wide horizontal pipelines (`flowchart LR`, multi-stage architecture).
   - **Final card**: synthesizes the full mental model diagram and includes 2–3 click-to-reveal self-check questions (`<details class="ds-quiz">`).
2. `decks/<topic-slug>/notes.md` — clean agent-readable mirror of every card's claim, Mermaid source, and citations, plus an empty `## Discussion Log` section.
3. Update `decks/index.json` and regenerate `decks/index.html`.
4. Run `python3 scripts/check-readability.py decks/<slug>/index.html`. Fix every card below Flesch 50 and every sentence over 28 words, then report the summary line.
5. Open `decks/<topic-slug>/index.html` in the user's browser (`xdg-open decks/<topic-slug>/index.html >/dev/null 2>&1 &` on Linux, `open` on macOS).

---

## Mode 2: Discuss a Deck

1. Read `decks/index.json`. Match the requested topic or slug.
   - **If not found** (or `decks/index.json` is missing): state that no deck exists for that topic and offer to create a new deck now (entering Mode 1).
2. Read `decks/<topic-slug>/notes.md` first (fast, low-token mirror of all cards and diagrams). Read `decks/<topic-slug>/index.html` only if editing cards.
3. Open `decks/<topic-slug>/index.html` in the browser (`xdg-open` / `open`) so the user can view the cards while discussing.
4. Answer questions by referencing specific card numbers (`Card 04`). Write the answer in plain language. When the discussion surfaces a new insight or the user asks to expand the deck:
   - Append the Q&A summary to `## Discussion Log` in `decks/<topic-slug>/notes.md`.
   - If requested, insert or append new cards to `decks/<topic-slug>/index.html`, sync `notes.md` and `decks/index.json`, and tell the user to refresh the browser tab.
