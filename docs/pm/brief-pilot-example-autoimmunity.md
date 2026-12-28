# Brief: Readable HTML of ground rules (rev. 3) + one draft example card (`autoimmunity-autoantibodies-b-cells`)

Date: 2026-12-28 · For: `/orchestrator`

## Goal

Produce two standalone, easy-to-read HTML files (no external CSS/JS dependencies, opens cleanly by double-clicking in any browser) to send to the medical reader (medical advisor, Norwegian ME Association) as email attachments:

1. **Ground rules (rev. 3) as HTML** — a faithful, clean HTML rendering of `docs/pm/ground-rules-draft.md` (rev. 3).
2. **One draft example card as HTML** — `autoimmunity-autoantibodies-b-cells` (including the rituximab trials, e.g. RituxME), evaluated strictly under `docs/pm/ground-rules-draft.md` (rev. 3) so the medical reader can see how the AI-assisted classification works in practice on a card they know first-hand.

## Why

An abstract rules document is hard to judge on its own. Showing one concrete, familiar card alongside the revised rules lets the medical reader spot practical strengths and flaws in a single review round, before the rules are locked and applied to the formal three-card pilot.

## Done when

1. **Ground rules HTML** (`docs/pm/preview-ground-rules-rev3.html`, or another agreed path under `docs/pm/`):
   - Renders the full text and tables of `docs/pm/ground-rules-draft.md` (rev. 3) with clean, readable typography, tables, and a clear top banner stating *"Draft (rev. 3) — not approved by any medical or research expert"*.
   - Self-contained single HTML file (inline CSS, no external assets).
2. **Draft example card HTML** (`docs/pm/preview-example-autoimmunity.html`, or alongside the rules HTML):
   - Prominent top banner: *"Draft example card for method review only — AI-proposed key findings, not approved by any medical or research expert, not published on ME Atlas"*.
   - **Step 1:** Proposes 2–4 key findings for `autoimmunity-autoantibodies-b-cells`, each explicitly tagged **Core** or **Supporting** (e.g. B-cell depletion / rituximab effect on symptoms, pathogenic autoantibodies such as GPCR/adrenergic/muscarinic, etc.), clearly noting that the medical reader may change them before a locked pilot.
   - **Step 2:** Evaluates the studies already in `cards/autoimmunity-autoantibodies-b-cells.yaml` against points 1–5 (`yes`, `no`, `not stated`, or `needs medical review` with a written reason), showing exact patient counts (`n`), effect sizes/CIs where reported in the source, and **verbatim source quotes** checked against cached records in `data/cache/` (never cited from memory — credibility rule 1). Computes each key finding's level (**A**, **B**, **C**, or **Not confirmed**) strictly according to rev. 3.
   - **Step 3 & 4:** Assigns the causal answer (*Difference only*, *Comes before the illness*, or *Tested by changing it*) per key finding and derives the hypothesis overview group (Groups 1–4, plus any *Mixed evidence* or *single unreplicated study* tag) mechanically from rev. 3.
   - Shows studies for and against side by side, with null studies given equal space, plus any large reviews noted separately (never deciding a level).
   - Self-contained single HTML file, clean and printable/readable in any browser.
3. **Verification:**
   - Every PMID, sample size, case definition, and quote on the example card is verified against `cards/autoimmunity-autoantibodies-b-cells.yaml` and `data/cache/` (zero hallucinated facts; anything unavailable in cache is marked `not stated` or `TODO: verify` per credibility rule 1).
   - Independent check (evaluator / `card-reviewer`) verifies that the example card follows rev. 3 mechanically without bending any rule.

## Out of scope

- Any change to `cards/`, `drafts/`, `src/`, `translations/`, or the live GitHub Pages site.
- Running the other two pilot cards (`inherited-genetic-risk`, `reduced-nk-cell-function`) — those wait until the medical reader reviews rev. 3 and this example card and the rules are locked.
- Fetching new papers outside what is already in `cards/autoimmunity-autoantibodies-b-cells.yaml` and `data/cache/` (unless a cached record is missing and needs a standard cached lookup).
- Building permanent Python pipeline or site-generator support for the new rules (only after the pilot succeeds).
