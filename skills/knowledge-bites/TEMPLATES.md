# Knowledge Bites — Standard Templates

All generated files use the **Dose Daylight** Hallmark material standard (`Schibsted Grotesk` 700 heads, `Instrument Sans` 400/500/600 body, `DM Mono` 400/500 labels/code, warm morning paper `oklch(98.2% 0.009 88)`, mint compartments, pharmacy green accent `oklch(48% 0.125 160)`) paired with **[Pele.run](https://pele.run/)** (`https://cdn.jsdelivr.net/npm/pele@1/dist/pele.global.js`) for fast interactive SVG diagrams.

---

## 1. `decks/index.json` Schema

```json
{
  "version": 1,
  "updatedAt": "2026-04-20",
  "decks": [
    {
      "slug": "effect-ts-core",
      "title": "Effect.ts Core Mental Model",
      "topic": "Effect.ts type channels, error tracking, and dependency context",
      "createdAt": "2026-04-20",
      "updatedAt": "2026-04-20",
      "cardCount": 8,
      "prerequisites": {
        "verified": ["TypeScript generics", "Union types"],
        "bridgedGaps": ["Typed error channels vs try/catch", "Context injection"]
      },
      "cards": [
        { "number": 1, "title": "Why promises hide failure and dependencies", "diagramType": "flowchart TB" },
        { "number": 2, "title": "The three channels of Effect<A, E, R>", "diagramType": "flowchart LR" }
      ]
    }
  ]
}
```

---

## 2. `decks/<topic-slug>/notes.md` Template

Future agent sessions read `notes.md` first so they can discuss any card without parsing raw HTML/SVG. Keep `notes.md` synchronized whenever cards are created or edited.

```markdown
---
slug: <topic-slug>
title: "<Deck Title>"
created_at: YYYY-MM-DD
updated_at: YYYY-MM-DD
card_count: <N>
prerequisites_verified:
  - "<verified prior 1>"
prerequisites_bridged:
  - "<gap bridged in deck>"
---

# <Deck Title>

## Prerequisite Audit
- **Verified priors**: <what user already knew>
- **Bridged gaps**: <what early cards teach to bridge into the core topic>

## Cards

### Card 01 — <Card Title>
- **Bite**: <core prose explanation>
- **Takeaway**: <1-sentence mental model>
- **Diagram (`<pele diagram type>`)**:
  ```mermaid
  <exact mermaid source>
  ```
- **Citations**:
  - [<Source Title — Section>](<https://...>)

---

### Card <N> — Mental Model Synthesis & Self-Check
- **Bite**: <end-to-end synthesis>
- **Takeaway**: <unified mental model>
- **Self-Check Questions**:
  1. **Q**: <question 1> — **A**: <answer 1>
  2. **Q**: <question 2> — **A**: <answer 2>

## Discussion Log
<!-- Append dated Q&A insights from Discuss Mode here -->
```

---

## 3. `decks/<topic-slug>/index.html` Template (Dose Daylight + Pele.run)

### Critical Pele.run Rules
1. **Escape attribute quotes** inside `data-mermaid="..."` (or put raw Mermaid text inside `<script type="text/plain" class="mermaid-src">` inside `.pele-host` so you never have to HTML-escape `<`, `>`, or `"`). **Always use `<script type="text/plain" class="mermaid-src">` inside `.pele-host`**—it prevents HTML entity bugs in Mermaid arrows (`-->`, `->>`).
2. **Mount only when visible**: Single-card view hides inactive cards with `hidden`. Mounting Pele on a hidden element measures width `0`. Always mount inside `requestAnimationFrame` after un-hiding a card, and call `.refresh()` if already mounted.
3. **Choose layout class per card**:
   - `.ds-grid` (default 2-column split) for `flowchart TB`, `sequenceDiagram`, `stateDiagram-v2`, or compact `classDiagram`.
   - `.ds-grid is-stacked` (full-width stacked) for wide `flowchart LR` pipelines or multi-stage architecture diagrams.
4. **Final card self-check quiz**: Use `<details class="ds-quiz"><summary>Question...</summary><div class="ds-quiz-ans">Answer...</div></details>` on the final synthesis card.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{{DECK_TITLE}} — Knowledge Bites</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Instrument+Sans:wght@400;500;600&family=Schibsted+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
  <script src="https://cdn.jsdelivr.net/npm/pele@1/dist/pele.global.js"></script>
  <style>
    /* Hallmark · component: card · genre: modern-minimal · theme: dose · states: 8 · contrast: pass · v2.0.0 */
    /* critique: Dose Daylight knowledge-bites deck with Pele.run live SVG diagrams */

    :root {
      --ds-bg: oklch(95.5% 0.010 92);
      --ds-paper: oklch(98.2% 0.009 88);
      --ds-paper-2: oklch(95.5% 0.022 158);
      --ds-tray-bg: oklch(99.6% 0.004 88);
      --ds-ink: oklch(21% 0.025 170);
      --ds-ink-2: oklch(32% 0.020 170);
      --ds-muted: oklch(48% 0.022 165);
      --ds-rule: oklch(86.5% 0.020 145);
      --ds-rule-2: oklch(78% 0.026 150);
      --ds-accent: oklch(48% 0.125 160);
      --ds-accent-soft: oklch(90% 0.065 160);
      --ds-accent-ink: oklch(99% 0.005 160);
      --ds-focus: oklch(45% 0.140 160);
      --ds-display: "Schibsted Grotesk", ui-sans-serif, system-ui, sans-serif;
      --ds-body: "Instrument Sans", ui-sans-serif, system-ui, sans-serif;
      --ds-mono: "DM Mono", ui-monospace, monospace;
      --dur-short: 150ms;
      --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
    }

    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html, body {
      overflow-x: clip;
      background: var(--ds-bg);
      color: var(--ds-ink);
      font-family: var(--ds-body);
      line-height: 1.65;
      -webkit-font-smoothing: antialiased;
    }

    .page {
      max-width: 1260px;
      margin: 0 auto;
      padding: 36px 28px 80px;
    }

    .deck-header {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
      padding-bottom: 24px;
      border-bottom: 1px solid var(--ds-rule);
      margin-bottom: 24px;
    }

    .back-link {
      display: inline-block;
      font-family: var(--ds-body);
      font-size: 0.9rem;
      font-weight: 600;
      color: var(--ds-accent);
      text-decoration: none;
      margin-bottom: 6px;
    }

    .back-link:hover {
      text-decoration: underline;
    }

    .deck-title {
      font-family: var(--ds-display);
      font-size: 1.55rem;
      font-weight: 700;
      letter-spacing: -0.03em;
      color: var(--ds-ink);
    }

    .deck-subtitle {
      font-size: 0.95rem;
      color: var(--ds-muted);
      margin-top: 4px;
    }

    .view-bar {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 24px;
    }

    .pill-strip {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    .jump-pill, .mode-btn {
      appearance: none;
      font-family: var(--ds-body);
      font-size: 0.88rem;
      font-weight: 600;
      padding: 8px 14px;
      border-radius: 10px;
      border: 1px solid var(--ds-rule);
      background: var(--ds-paper);
      color: var(--ds-ink);
      cursor: pointer;
      transition: transform var(--dur-short) var(--ease-out), opacity var(--dur-short) var(--ease-out);
    }

    .jump-pill:hover, .mode-btn:hover {
      opacity: 0.85;
    }

    .jump-pill:focus-visible, .mode-btn:focus-visible {
      outline: 2px solid var(--ds-focus);
      outline-offset: 2px;
    }

    .jump-pill[aria-current="true"], .mode-btn[aria-pressed="true"] {
      background: var(--ds-accent);
      border-color: var(--ds-accent);
      color: var(--ds-accent-ink);
    }

    .progress-track {
      width: 100%;
      height: 6px;
      background: var(--ds-rule);
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 32px;
    }

    .progress-fill {
      height: 100%;
      background: var(--ds-accent);
      width: 0%;
    }

    .cards-stack {
      display: grid;
      grid-template-columns: minmax(0, 1fr);
      gap: 44px;
    }

    .card-dose {
      background: var(--ds-paper);
      color: var(--ds-ink);
      border: 1px solid var(--ds-rule);
      border-radius: 18px;
      padding: 42px 46px;
      box-shadow: 0 1px 2px oklch(30% 0.03 165 / 0.06), 0 20px 42px -24px oklch(35% 0.06 165 / 0.16);
    }

    .card-dose[hidden] {
      display: none;
    }

    .card-dose .ds-top {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding-bottom: 24px;
      border-bottom: 1px solid var(--ds-rule);
      margin-bottom: 36px;
    }

    .card-dose .ds-meta {
      font-family: var(--ds-body);
      font-size: 0.95rem;
      font-weight: 500;
      color: var(--ds-muted);
    }

    .card-dose .ds-badges {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .card-dose .ds-diagram-tag {
      font-family: var(--ds-mono);
      font-size: 0.82rem;
      color: var(--ds-muted);
      background: var(--ds-tray-bg);
      border: 1px solid var(--ds-rule);
      padding: 5px 12px;
      border-radius: 999px;
    }

    .card-dose .ds-pill {
      font-family: var(--ds-mono);
      font-size: 0.88rem;
      font-weight: 500;
      color: var(--ds-ink);
      background: var(--ds-accent-soft);
      padding: 6px 16px;
      border-radius: 999px;
    }

    .card-dose .ds-grid {
      display: grid;
      grid-template-columns: minmax(0, 0.95fr) minmax(0, 1.2fr);
      gap: 44px;
      align-items: start;
      margin-bottom: 36px;
    }

    .card-dose .ds-grid.is-stacked {
      grid-template-columns: minmax(0, 1fr);
      gap: 32px;
    }

    .card-dose .ds-title {
      font-family: var(--ds-display);
      font-size: 2.05rem;
      font-weight: 700;
      letter-spacing: -0.03em;
      line-height: 1.15;
      color: var(--ds-ink);
      margin-bottom: 20px;
      overflow-wrap: break-word;
    }

    .card-dose .ds-prose {
      font-family: var(--ds-body);
      font-size: 1.08rem;
      line-height: 1.74;
      color: var(--ds-ink-2);
      margin-bottom: 28px;
    }

    .card-dose .ds-prose code {
      font-family: var(--ds-mono);
      font-size: 0.92rem;
      background: var(--ds-paper-2);
      color: var(--ds-ink);
      padding: 2px 8px;
      border-radius: 6px;
    }

    .card-dose .ds-stamp-box {
      background: var(--ds-paper-2);
      border: 1px solid var(--ds-rule);
      border-left: 3px solid var(--ds-accent);
      border-radius: 14px;
      padding: 20px 24px;
    }

    .card-dose .ds-stamp-label {
      font-family: var(--ds-body);
      font-size: 0.86rem;
      font-weight: 600;
      color: var(--ds-accent);
      margin-bottom: 6px;
    }

    .card-dose .ds-stamp-copy {
      font-family: var(--ds-body);
      font-size: 1.02rem;
      font-weight: 500;
      line-height: 1.58;
      color: var(--ds-ink);
    }

    /* Self-check quiz on final card */
    .ds-quiz-list {
      margin-top: 24px;
      display: grid;
      gap: 12px;
    }

    .ds-quiz {
      background: var(--ds-tray-bg);
      border: 1px solid var(--ds-rule);
      border-radius: 12px;
      padding: 14px 18px;
    }

    .ds-quiz summary {
      font-family: var(--ds-body);
      font-size: 0.98rem;
      font-weight: 600;
      color: var(--ds-ink);
      cursor: pointer;
    }

    .ds-quiz-ans {
      margin-top: 10px;
      padding-top: 10px;
      border-top: 1px solid var(--ds-rule);
      font-size: 0.96rem;
      color: var(--ds-ink-2);
      line-height: 1.65;
    }

    /* Pele.run diagram tray */
    .card-dose .ds-tray {
      background: var(--ds-tray-bg);
      border: 1px solid var(--ds-rule);
      border-radius: 16px;
      padding: 24px 26px;
    }

    .pele-host,
    .pele {
      --pele-bg: #fcfbf7;
      --pele-fg: #132a24;
      --pele-fg-on-light: #132a24;
      --pele-fg-on-dark: #fcfbf7;
      --pele-muted: #526b64;
      --pele-line: #21453b;
      --pele-surface: #eef6f2;
      --pele-surface-alt: #e3f0ea;
      --pele-border: #8ab3a5;
      --pele-accent: #177a5c;
      --pele-critical: #c24d2c;
      --pele-error: #c24d2c;
      --pele-font: "Instrument Sans", ui-sans-serif, system-ui, sans-serif;
      --pele-font-mono: "DM Mono", ui-monospace, monospace;
      --pele-radius: 8px;
      --pele-series-1: #177a5c;
      --pele-series-2: #2b6f96;
      --pele-series-3: #d4822a;
      --pele-series-4: #b84a27;
      --pele-series-5: #528f7b;
      --pele-series-6: #685796;
    }

    .pele-host {
      width: 100%;
      min-height: 230px;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
    }

    .card-dose .ds-tray-foot {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      font-family: var(--ds-body);
      font-size: 0.88rem;
      color: var(--ds-muted);
      margin-top: 16px;
      padding-top: 14px;
      border-top: 1px solid var(--ds-rule);
    }

    .card-dose .zoom-hint {
      font-family: var(--ds-mono);
      font-size: 0.8rem;
      color: var(--ds-muted);
    }

    .card-dose .ds-foot {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
      padding-top: 24px;
      border-top: 1px solid var(--ds-rule);
    }

    .card-dose .ds-sources {
      display: flex;
      flex-wrap: wrap;
      gap: 18px;
      font-family: var(--ds-body);
      font-size: 0.92rem;
      color: var(--ds-muted);
    }

    .card-dose .ds-sources a {
      color: var(--ds-ink-2);
      font-weight: 500;
      text-decoration: underline;
      text-decoration-color: var(--ds-rule-2);
      text-underline-offset: 0.22em;
    }

    .card-dose .ds-sources a:hover {
      color: var(--ds-accent);
      text-decoration-color: var(--ds-accent);
    }

    .card-dose .ds-nav {
      display: flex;
      gap: 10px;
    }

    .card-dose .ds-btn {
      font-family: var(--ds-body);
      font-size: 0.94rem;
      font-weight: 600;
      height: 44px;
      padding: 0 20px;
      border-radius: 10px;
      border: 1px solid var(--ds-rule);
      background: var(--ds-tray-bg);
      color: var(--ds-ink);
      cursor: pointer;
    }

    .card-dose .ds-btn:disabled {
      opacity: 0.45;
      cursor: not-allowed;
    }

    .card-dose .ds-btn-green {
      background: var(--ds-accent);
      border-color: var(--ds-accent);
      color: var(--ds-accent-ink);
    }

    @media (max-width: 960px) {
      .card-dose {
        padding: 28px 22px;
      }
      .card-dose .ds-grid {
        grid-template-columns: minmax(0, 1fr);
        gap: 28px;
      }
    }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after {
        transition-duration: 0.01ms !important;
      }
    }
  </style>
</head>
<body>
  <main class="page">
    <header class="deck-header">
      <div>
        <a class="back-link" href="../index.html">← All Knowledge Bite Decks</a>
        <h1 class="deck-title">{{DECK_TITLE}}</h1>
        <p class="deck-subtitle">{{DECK_SUBTITLE}}</p>
      </div>
      <button class="mode-btn" type="button" id="toggle-view" aria-pressed="false">Switch to Scroll All Cards</button>
    </header>

    <div class="view-bar">
      <div class="pill-strip" role="tablist" aria-label="Jump to card">
        <!-- One button per card (0-indexed) -->
        <button class="jump-pill" type="button" data-card="0" aria-current="true">01</button>
      </div>
      <div class="deck-subtitle">Use <code>←</code> / <code>→</code> keys · Ctrl+wheel or double-click diagram to zoom</div>
    </div>

    <div class="progress-track" aria-hidden="true">
      <div class="progress-fill" id="progress-fill"></div>
    </div>

    <div class="cards-stack" id="cards-stack">

      <!-- REPEAT PER CARD (0-indexed data-index) -->
      <article class="card-dose" data-index="0">
        <header class="ds-top">
          <span class="ds-meta">{{DECK_TITLE}} · {{CARD_CONTEXT}}</span>
          <div class="ds-badges">
            <span class="ds-diagram-tag">pele: {{DIAGRAM_TYPE}}</span>
            <span class="ds-pill">Card 01 / {{TOTAL_CARDS_PADDED}}</span>
          </div>
        </header>

        <!-- Use "ds-grid" for split or "ds-grid is-stacked" for wide horizontal diagrams -->
        <div class="ds-grid">
          <div>
            <h2 class="ds-title">{{CARD_TITLE}}</h2>
            <p class="ds-prose">{{CARD_PROSE}}</p>

            <div class="ds-stamp-box">
              <div class="ds-stamp-label">Core takeaway</div>
              <div class="ds-stamp-copy">{{CARD_TAKEAWAY}}</div>
            </div>

            <!-- Optional on final card: self-check quiz -->
            <!--
            <div class="ds-quiz-list">
              <details class="ds-quiz">
                <summary>Self-check 1: {{QUESTION_1}}</summary>
                <div class="ds-quiz-ans">{{ANSWER_1}}</div>
              </details>
            </div>
            -->
          </div>

          <div class="ds-tray">
            <div class="pele-host">
              <script type="text/plain" class="mermaid-src">
flowchart TB
  A["Step 1"] --> B["Step 2"]
              </script>
            </div>
            <div class="ds-tray-foot">
              <span>{{DIAGRAM_CAPTION}}</span>
              <span class="zoom-hint">Ctrl+Wheel / Double-click to zoom</span>
            </div>
          </div>
        </div>

        <footer class="ds-foot">
          <div class="ds-sources">
            <span>References:</span>
            <a href="{{CITATION_URL_1}}" target="_blank" rel="noopener">{{CITATION_LABEL_1}}</a>
          </div>
          <div class="ds-nav">
            <button class="ds-btn" type="button" data-prev disabled>← Previous</button>
            <button class="ds-btn ds-btn-green" type="button" data-next>Card 02 →</button>
          </div>
        </footer>
      </article>

    </div>
  </main>

  <script>
    const cards = Array.from(document.querySelectorAll('.card-dose'));
    const pills = Array.from(document.querySelectorAll('.jump-pill'));
    const toggleBtn = document.getElementById('toggle-view');
    const progressFill = document.getElementById('progress-fill');
    const mountedMap = new Map();
    let currentIndex = 0;
    let scrollAllMode = false;

    function mountCardDiagram(card) {
      const host = card.querySelector('.pele-host');
      if (!host) return;
      if (mountedMap.has(host)) {
        mountedMap.get(host).refresh();
        return;
      }
      const srcNode = host.querySelector('.mermaid-src');
      const source = srcNode ? srcNode.textContent.trim() : (host.getAttribute('data-mermaid') || '');
      if (!source) return;
      if (window.pele && typeof window.pele.mount === 'function') {
        host.innerHTML = '';
        const instance = window.pele.mount(host, source, { zoom: true });
        mountedMap.set(host, instance);
      } else {
        host.innerHTML = '<pre class="mermaid">' + source + '</pre>';
      }
    }

    function updateView() {
      cards.forEach((card, idx) => {
        const visible = scrollAllMode || idx === currentIndex;
        card.hidden = !visible;
        if (visible) {
          requestAnimationFrame(() => mountCardDiagram(card));
        }
      });
      pills.forEach((pill, idx) => {
        pill.setAttribute('aria-current', String(!scrollAllMode && idx === currentIndex));
      });
      const pct = scrollAllMode ? 100 : ((currentIndex + 1) / cards.length) * 100;
      progressFill.style.width = pct + '%';
    }

    function goToCard(idx) {
      if (idx < 0 || idx >= cards.length) return;
      currentIndex = idx;
      if (scrollAllMode) {
        cards[idx].scrollIntoView({ behavior: 'smooth', block: 'start' });
      } else {
        updateView();
      }
    }

    pills.forEach((pill) => {
      pill.addEventListener('click', () => {
        const idx = Number(pill.getAttribute('data-card'));
        goToCard(idx);
      });
    });

    document.querySelectorAll('[data-prev]').forEach((btn) => {
      btn.addEventListener('click', () => goToCard(currentIndex - 1));
    });

    document.querySelectorAll('[data-next]').forEach((btn) => {
      btn.addEventListener('click', () => goToCard(currentIndex + 1));
    });

    toggleBtn.addEventListener('click', () => {
      scrollAllMode = !scrollAllMode;
      toggleBtn.setAttribute('aria-pressed', String(scrollAllMode));
      toggleBtn.textContent = scrollAllMode ? 'Switch to Single Card View' : 'Switch to Scroll All Cards';
      updateView();
    });

    window.addEventListener('keydown', (e) => {
      if (scrollAllMode) return;
      if (e.key === 'ArrowRight') goToCard(currentIndex + 1);
      if (e.key === 'ArrowLeft') goToCard(currentIndex - 1);
    });

    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(() => updateView());
    } else {
      updateView();
    }
  </script>
</body>
</html>
```

---

## 4. `decks/index.html` Dashboard Template

Regenerate `decks/index.html` from `decks/index.json` whenever a deck is created or updated.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Knowledge Bite Decks</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Instrument+Sans:wght@400;500;600&family=Schibsted+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
  <style>
    /* Hallmark · component: card · genre: modern-minimal · theme: dose · states: 8 · contrast: pass · v2.0.0 */
    /* critique: Dose Daylight deck index dashboard */

    :root {
      --ds-bg: oklch(95.5% 0.010 92);
      --ds-paper: oklch(98.2% 0.009 88);
      --ds-paper-2: oklch(95.5% 0.022 158);
      --ds-ink: oklch(21% 0.025 170);
      --ds-ink-2: oklch(32% 0.020 170);
      --ds-muted: oklch(48% 0.022 165);
      --ds-rule: oklch(86.5% 0.020 145);
      --ds-accent: oklch(48% 0.125 160);
      --ds-accent-soft: oklch(90% 0.065 160);
      --ds-accent-ink: oklch(99% 0.005 160);
      --ds-display: "Schibsted Grotesk", ui-sans-serif, system-ui, sans-serif;
      --ds-body: "Instrument Sans", ui-sans-serif, system-ui, sans-serif;
      --ds-mono: "DM Mono", ui-monospace, monospace;
    }

    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html, body {
      overflow-x: clip;
      background: var(--ds-bg);
      color: var(--ds-ink);
      font-family: var(--ds-body);
      line-height: 1.65;
      -webkit-font-smoothing: antialiased;
    }

    .page {
      max-width: 1180px;
      margin: 0 auto;
      padding: 44px 28px 80px;
    }

    .head {
      padding-bottom: 24px;
      border-bottom: 1px solid var(--ds-rule);
      margin-bottom: 36px;
    }

    .title {
      font-family: var(--ds-display);
      font-size: 2rem;
      font-weight: 700;
      letter-spacing: -0.03em;
    }

    .sub {
      color: var(--ds-muted);
      font-size: 1rem;
      margin-top: 6px;
    }

    .deck-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
      gap: 24px;
    }

    .deck-card {
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 20px;
      background: var(--ds-paper);
      border: 1px solid var(--ds-rule);
      border-radius: 16px;
      padding: 28px;
      text-decoration: none;
      color: var(--ds-ink);
      box-shadow: 0 1px 2px oklch(30% 0.03 165 / 0.05), 0 16px 32px -20px oklch(35% 0.06 165 / 0.14);
    }

    .deck-card:hover {
      border-color: var(--ds-accent);
    }

    .deck-meta {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .deck-count {
      font-family: var(--ds-mono);
      font-size: 0.84rem;
      background: var(--ds-accent-soft);
      color: var(--ds-ink);
      padding: 4px 12px;
      border-radius: 999px;
    }

    .deck-date {
      font-family: var(--ds-mono);
      font-size: 0.82rem;
      color: var(--ds-muted);
    }

    .deck-name {
      font-family: var(--ds-display);
      font-size: 1.35rem;
      font-weight: 700;
      letter-spacing: -0.025em;
      line-height: 1.2;
      margin-top: 12px;
    }

    .deck-desc {
      color: var(--ds-ink-2);
      font-size: 0.96rem;
      margin-top: 8px;
    }

    .deck-open {
      font-weight: 600;
      font-size: 0.92rem;
      color: var(--ds-accent);
    }
  </style>
</head>
<body>
  <main class="page">
    <header class="head">
      <h1 class="title">Knowledge Bite Decks</h1>
      <p class="sub">Interactive step-by-step concept decks built from verified prior knowledge</p>
    </header>
    <div class="deck-grid">
      <!-- Repeat per deck in decks/index.json -->
      <a class="deck-card" href="./{{DECK_SLUG}}/index.html">
        <div>
          <div class="deck-meta">
            <span class="deck-count">{{CARD_COUNT}} cards</span>
            <span class="deck-date">{{UPDATED_AT}}</span>
          </div>
          <h2 class="deck-name">{{DECK_TITLE}}</h2>
          <p class="deck-desc">{{DECK_TOPIC}}</p>
        </div>
        <span class="deck-open">Open deck →</span>
      </a>
    </div>
  </main>
</body>
</html>
```
