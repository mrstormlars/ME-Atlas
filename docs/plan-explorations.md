# Plan: Parallel Creative Exploration Track (`explorations/`)

Created 2026-12-04. Reference ruling: `docs/pm/DECISIONS.md` (2026-12-04).

## 1. Purpose

ME Atlas already maps and grades published evidence in `cards/` and surfaces untested connections mechanically on the gaps page. However, mechanical gap-counting cannot tell whether an untested link is biologically plausible, whether a loop across several cards could explain post-exertional malaise (PEM) and illness persistence, or whether a mechanism studied in another medical field resolves a paradox in ME/CFS.

The exploration track is a parallel, non-published workspace (`explorations/`) that uses cross-disciplinary LLM breadth under strict methodological constraints to generate concrete, falsifiable research leads connecting existing ME Atlas cards. Its audience is researchers looking for specific hypotheses worth testing — not patients seeking clinical guidance, and not the public evidence base.

## 2. Hard Boundaries (Non-Negotiable)

To protect ME Atlas's credibility (`CLAUDE.md` credibility rules 1–5), `explorations/` sits behind a watertight wall from the evidence pipeline:

1. **Watertight separation from `cards/`, `drafts/`, and the static site.**
   - Exploration leads are never published on the ME Atlas website, never copied into `drafts/` or `cards/`, and never cited as evidence on any card.
   - A lead can only influence `cards/` indirectly if external researchers actually run a study, publish peer-reviewed results, and those results later enter the audited weekly fetch -> review -> audit pipeline as ordinary literature.
2. **No treatment advice or drug recommendations (Credibility Rule 3).**
   - Leads may propose mechanistic pathways, diagnostic assays, or observational/experimental falsification tests, never clinical interventions, off-label drug recommendations, or dosing suggestions.
3. **Zero hallucinated citations (Credibility Rule 1).**
   - Every PMID or DOI cited in an exploration document must either already appear in a published card in `cards/` (verified against that card file in the session) or be fetched directly from PubMed / Europe PMC in the session with exact title and year.
   - All remaining biomedical reasoning drawn from model training knowledge must be placed in a clearly labelled **"Unverified general medical knowledge & speculative reasoning"** section and never dressed up as a cited reference.

## 3. The Four Analytical Lenses

Leads are generated through four distinct analytical lenses:

1. **Lens 1 — Self-reinforcing feedback loops (`A -> B -> C -> A`) filtered through PEM and chronicity.**
   - Looks for closed loops across 2–4 existing hypothesis cards that explain why ME/CFS persists after an acute trigger (such as an infection) has cleared, and why exertion triggers a crash rather than normal recovery.
2. **Lens 2 — Cross-disciplinary Swanson bridges (`A -> X -> B`).**
   - Connects two ME Atlas hypotheses (`A` and `B`) that are rarely studied together via an intermediate mechanism `X` imported from a neighbouring medical field (e.g., rheumatology, hepatology, exercise physiology, neuroimmunology, critical care).
3. **Lens 3 — Paradox and timescale filter.**
   - Targets specific timing signatures or apparent contradictions in ME/CFS — such as the 12–48 hour delayed onset of PEM after exertion, or low basal cortisol co-existing with sympathetic dominance — and proposes concrete physiological mechanisms that generate that exact timescale or sign reversal.
4. **Lens 4 — Multi-marker disease analogies.**
   - Identifies better-studied conditions that share 3–4 of ME Atlas's documented dysfunctions simultaneously, to surface established assays, biomarkers, or experimental paradigms that have not yet been run in ME/CFS cohorts.

## 4. The Three-Step Funnel

Every candidate lead must pass sequentially through three steps before receiving a status label:

### Step 1: Constrained Creative Draft
- **Anti-handwaving rule:** Every link in the proposed mechanistic chain must name specific cell types, receptors, enzymes, metabolites, signalling pathways, or anatomical/physiological mechanisms. Generic buzzwords alone (e.g., "inflammation", "immune dysregulation", "mitochondrial stress", "autonomic imbalance") are forbidden unless anchored to a named concrete mediator and measurable readout.
- **Falsifiability:** Must state a concrete prediction and study design specifying both what observation would support the lead and what observation would refute it.
- **Registry check:** Must be checked against `registry/resources.yaml` (existing ME/CFS biobanks, cohorts, and omics datasets) and `registry/trials.yaml` (ongoing or completed clinical trials) to see whether data already exist to test the prediction or whether a trial is already probing the pathway.

### Step 2: Lightweight PubMed Reality Check
- Using PubMed E-utilities (and existing `cards/`), check two questions:
  1. **ME/CFS overlap:** Has `A + B` (or the proposed mechanism itself) already been directly studied or published in ME/CFS?
  2. **Bridge plausibility:** Do fetched, peer-reviewed human/medical PubMed records support the component links (`A -> X` and `X -> B`) outside ME/CFS?
- Only verified fetched PMIDs/DOIs (or PMIDs verified inside `cards/`) may enter the literature section. Anything unverified remains explicitly flagged as unverified model knowledge.

### Step 3: Independent Devil's Advocate Review
- Run in a **fresh context** (no shared drafting rationale) acting as a sceptical biomedical reviewer.
- Attempts to dismantle or falsify the lead:
  - Checks whether the proposed mechanism conflicts with studies listed under `contradicts` on the connected `cards/`.
  - Flags any remaining handwaving, timescale mismatches, or physiological implausibility (e.g., wrong tissue compartment, concentration orders of magnitude off, confounder like deconditioning or medication).
  - Assigns one of four statuses:
    - `promising` — Mechanistically specific, survives skeletal PubMed and `contradicts` checks, and yields a sharp, realistic falsifiable test.
    - `early_idea` — Interesting angle, but key mechanistic links or feasibility details remain under-specified or unverified.
    - `already_known` — The core connection is already directly tested or established in published ME/CFS literature.
    - `discarded` — Refuted by existing `contradicts` studies, physiologically implausible, or collapses into generic handwaving under scrutiny.
  - **Distilled kernel triage (3–9, Option 1 per `docs/pm/DECISIONS.md` 2026-12-04):** Extracts any salvageable, narrow empirical tests into `explorations/KERNELS.md` and scores each 1–3 on **Novelty & specificity**, **Plausibility against cards**, and **Testability & low barrier** (summed **3–9**, tie-breaking by Plausibility, then Novelty, then Kernel ID) along with its biggest falsifying caveat. This 3–9 score is strictly internal triage (never scientific evidence grading) and is assigned only by the independent Devil's Advocate in a fresh context, never by the drafter.

## 5. Execution Roadmap & Checklists (Phase 1 & Phase 2)

Every completed round checks off the item below **and** updates the 20 × 4 coverage matrix in Section 6.

### Phase 1 — Breadth & Validation (all 20 cards + all 4 lenses)

- [x] **Setup:** Directory structure, template, 3–9 kernel triage scale, `KERNELS.md` (PR #132)
- [x] **Round 1 — Lens 1 (Feedback loops):** Leads `001`–`003`, 9 cards covered, 5 kernels (PR #132)
- [x] **Round 2 — Lens 2 (Swanson bridges):** Leads `004`–`006`, 6 new cards covered (15/20 total), 5 new kernels, first `discarded` lead (PR #133)
- [ ] **Round 3 — Cover the 5 remaining untouched cards** (`autoimmunity-autoantibodies-b-cells`, `infection-trigger`, `mast-cell-activation`, `persistent-enterovirus-infection`, `small-fibre-neuropathy`) via Lens 2 Swanson bridges (3 leads `007`–`009`; pair the 5th untouched card with a complementary card not yet seen under Lens 2) -> **20/20 cards covered**
- [ ] **Round 4 — Lens 3 (Paradox & timescale filter):** 3 leads (`010`–`012`) targeting 12–48 h delayed PEM kinetics and sharp cross-card paradoxes
- [ ] **Round 5 — Lens 4 (Multi-marker disease analogies):** 3 leads (`013`–`015`) importing specific assays/mechanisms from neighbouring conditions sharing 3–4 ME Atlas dysfunctions
- [ ] **Phase 1 Stop/Go Checkpoint (founder review):** Review `KERNELS.md` top scorers (7–9/9) across all 4 lenses and confirm whether to proceed to Phase 2 (systematic 20 × 4 matrix completion) and/or deep-dive top kernels

### Phase 2 — Systematic 20 × 4 Matrix Completion & Top-Kernel Deep-Dive (contingent on Phase 1 checkpoint)

- [ ] **Round 6 — Lens 1 expansion:** Cover remaining biologically suitable cards not yet seen under Lens 1 (mark structurally unsuitable upstream cards `n/a` with reason rather than forcing loops)
- [ ] **Round 7 — Lens 2 expansion:** High-value unlinked pairs among cards not yet seen under Lens 2
- [ ] **Round 8 — Lens 3 expansion:** Remaining cards with genuine timescale/paradox tension (mark structurally non-applicable cards `n/a`)
- [ ] **Round 9 — Lens 4 expansion:** Remaining cards via multi-marker disease analogies
- [ ] **Round 10 — Top-Kernel Deep-Dive & Preprint Audit:** Deep-check every 7–9/9 kernel in `KERNELS.md` (recent preprints/literature, statistical power, 1-page researcher brief per surviving kernel)
- [ ] **External Feedback Checkpoint (founder decision):** Select the 2–3 strongest surviving kernels to share with an ME/CFS researcher or Science for ME for critique

## 6. 20 × 4 Card × Lens Coverage Matrix

Every completed round **must** update both the Section 5 checklist above and this coverage matrix.

**Cell legend:**
- `NNN` — Covered by lead `NNN` (e.g., `001`)
- `NNN (discarded)` — Covered by lead `NNN` and assigned status `discarded` (do not repeat the same mechanism)
- `—` — Not yet covered
- `n/a (<reason>)` — Deliberately skipped when a lens is structurally ill-suited to that card (e.g., germline `inherited-genetic-risk` or past `infection-trigger` inside a 12–48 h acute PEM kinetic mechanism), rather than forcing handwaving

| Card slug | Layer | Lens 1 (Loops) | Lens 2 (Swanson) | Lens 3 (Paradox) | Lens 4 (Analogy) |
|---|---|---|---|---|---|
| `autoimmunity-autoantibodies-b-cells` | `mechanism` | — | — | — | — |
| `autonomic-imbalance` | `dysfunction` | 002 | — | — | — |
| `brain-and-brainstem-mri-changes` | `dysfunction` | — | 005 | — | — |
| `circadian-rhythm-disruption` | `dysfunction` | — | 006 | — | — |
| `endothelial-dysfunction` | `dysfunction` | 001 | — | — | — |
| `gut-microbiome` | `mechanism` | 002 | — | — | — |
| `herpesvirus-reactivation` | `mechanism` | 003 | — | — | — |
| `hpa-axis-cortisol` | `dysfunction` | — | 004 (discarded) | — | — |
| `immune-cell-gene-expression` | `dysfunction` | 003 | — | — | — |
| `impaired-energy-production-after-exertion` | `dysfunction` | 001 | — | — | — |
| `infection-trigger` | `trigger` | — | — | — | — |
| `inherited-genetic-risk` | `predisposition` | — | 005 | — | — |
| `mast-cell-activation` | `dysfunction` | — | — | — | — |
| `neuroinflammation` | `dysfunction` | 002 | — | — | — |
| `orthostatic-intolerance-cerebral-blood-flow` | `dysfunction` | — | 006 | — | — |
| `oxidative-nitrosative-stress` | `dysfunction` | 001 | — | — | — |
| `persistent-enterovirus-infection` | `mechanism` | — | — | — | — |
| `reduced-nk-cell-function` | `dysfunction` | 003 | — | — | — |
| `small-fibre-neuropathy` | `dysfunction` | — | — | — | — |
| `tryptophan-kynurenine-metabolism` | `dysfunction` | — | 004 (discarded) | — | — |

## 7. Tool-Agnostic Runbook (Antigravity & Claude Code)

Any fresh session in either Antigravity or Claude Code can execute the next unchecked round using this section alone, without prior chat history.

### 7.1 Role & Platform Mapping

| Role | Purpose | Antigravity (`invoke_subagent`, per `docs/pm/DECISIONS.md` 2026-12-04) | Claude Code (`Agent` / `Task` tool, fresh isolated subagent per role) |
|---|---|---|---|
| **Orchestrator** | Selects next unchecked round, coordinates steps, enforces boundaries, opens PR | Main session (founder-selected model) | Main session (`opus`) |
| **Drafter** | Drafts 3 non-overlapping leads (`Steps 1 & 2` of funnel) with live PubMed & registry checks | `inherit` (never `pro` unless founder explicitly requests it) | `opus` |
| **Devil's Advocate** *(1 fresh read-only agent per lead)* | Independently falsifies 1 lead against `cards/`, writes Section 8 & 3–9 kernel scores | `inherit` (3 parallel read-only subagents) | `opus` (3 parallel read-only subagents) |
| **Worker / Integrator** | Integrates verbatim Section 8, updates `INDEX.md`, re-sorts `KERNELS.md`, updates roadmap/matrix & `STATUS.md` | `flash` | `sonnet` |
| **Contract Evaluator** | Fresh-context audit of diff scope, citations, arithmetic, sorting, and rules (`PASS` / `FAIL`) | `inherit` | `opus` |

### 7.2 Step-by-Step Round Checklist (Steps 0–5)

- **Step 0 — Orient & branch:**
  1. Read `docs/plan-explorations.md` (find the first unchecked round in Section 5 and open cells in Section 6), `explorations/INDEX.md`, and `explorations/KERNELS.md`.
  2. Run `uv run python -m me_atlas.map report` to view current unlinked/proposed map gaps.
  3. Create branch `docs/explorations-round<N>` from `main` (never commit or push directly to `main`).

- **Step 1 — Constrained Creative Draft + PubMed Reality Check (Drafter, fresh subagent, heavy tier):**
  1. Pick **3 non-overlapping leads** matching the round's lens and target cards.
  2. Read the full `cards/*.yaml` files for every candidate card (especially `contradicts`, `contested`, `level`, and `explains_pem`) *before* choosing mechanisms.
  3. Obey the anti-handwaving rule and Round 1–2 lessons:
     - Name specific cell types, receptors, enzymes, metabolites, pathways, or measurable physiological parameters.
     - **Never** force a 12–48 h delayed PEM cascade onto a baseline, germline, or diurnal mechanism when the cards show `explains_pem: false` — state the resting/diurnal scope honestly.
     - Flag animal, *in vitro*, or non-ME/CFS disease studies explicitly in Section 6b.
  4. Run live PubMed E-utilities checks (`esummary.fcgi` / `efetch.fcgi` / `esearch.fcgi`) via `uv run python` (`me_atlas.http.load_dotenv` + `httpx` against `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/` using `CONTACT_EMAIL` and optional `NCBI_API_KEY`, respecting NCBI rate limits and **never writing to `data/cache/pubmed/`**).
  5. Enforce strict section & citation hygiene:
     - Every non-card PMID cited anywhere in Sections 1–6 **must** appear in Section 6 with its full verbatim italicized PubMed title and 4-digit `(YYYY)` year.
     - **Zero** PMIDs and **zero** bare 7–9 digit numbers in Section 7 (*Unverified general medical knowledge & speculative reasoning*).
     - Check `registry/trials.yaml` and `registry/resources.yaml` and use only verified NCT IDs and resource names.
     - Zero treatment advice or drug recommendations (Credibility Rule 3).
     - Set metadata `Status` to `` `draft` `` and leave Section 8 as the `TEMPLATE.md` pending placeholder.

- **Step 2 — Independent Devil's Advocates (3 fresh read-only subagents in parallel, 1 per lead, heavy tier):**
  1. Give each skeptic **only**: `explorations/README.md`, `explorations/TEMPLATE.md`, `explorations/KERNELS.md` (for 3–9 score calibration), the single lead file, and its connected `cards/*.yaml` files — **never** the drafter's scratchpad or rationale.
  2. Instruct each skeptic to check:
     - Handwaving and physiological, anatomical, kinetic, or stoichiometric plausibility.
     - Every `role: contradicts` and `contested` study on the connected `cards/*.yaml` files.
     - Citation hygiene (unverified PMIDs, case-definition drift, missing preclinical caveats, or treatment advice).
  3. Return verbatim Section 8 (with subsections *Strongest objections*, *Handwaving / physiological plausibility check*, *Conflicts with card `contradicts` studies*, *Status verdict & rationale* assigning `promising` / `early_idea` / `already_known` / `discarded`, and *Distilled testable kernels & triage scores (3–9)* with 1–2 kernels scored 1–3 × 3 = 3–9 and biggest falsifying caveats) plus a one-line `INDEX.md` summary.

- **Step 3 — Integration (Worker / Integrator, fast/medium tier):**
  1. Update each lead's metadata `Status` and replace Section 8 verbatim (do **not** alter Sections 1–7).
  2. Append the 3 new rows to `explorations/INDEX.md` with relative title links, lens, exact card slugs, status, and summary.
  3. Merge new kernels into `explorations/KERNELS.md` and re-sort **all** kernels strictly descending by `Total`, tie-break `Plaus.` (desc) -> `Novelty` (desc) -> `Kernel ID` (asc), renumbering Rank `1..N` and ordering the `## Score rationales & falsifying caveats` bullets in the exact same `1..N` order (preserving existing rows/bullets verbatim).
  4. Check off the round in Section 5 and populate the newly covered cells in Section 6 of `docs/plan-explorations.md`.
  5. Update priority 3 in `docs/pm/STATUS.md` with the round number, branch, verdicts, and updated `KERNELS.md` counts.

- **Step 4 — Independent Contract Evaluation (Contract Evaluator, fresh subagent, heavy tier):**
  1. Verify branch (`docs/explorations-round<N>`) and watertight boundary: **zero** touches to `cards/`, `drafts/`, `src/`, `tests/`, `content/`, `translations/`, `.github/`, or `data/` (especially `data/cache/pubmed/`).
  2. Verify all `../cards/<slug>.yaml` paths and relative Markdown links across new leads, `INDEX.md`, and `KERNELS.md`.
  3. Exhaustively audit every PMID across all new leads + `INDEX.md` + `KERNELS.md`: every non-card PMID appears in Section 6 with full verbatim title + 4-digit year; 0 PMIDs and 0 bare 7–9 digit numbers appear in Section 7.
  4. Verify all NCT IDs and resource names against `registry/trials.yaml` and `registry/resources.yaml`.
  5. Verify `KERNELS.md` arithmetic (`Novelty + Plaus. + Testab. = Total`) and exact tie-break sort order (`Total` desc -> `Plaus.` desc -> `Novelty` desc -> `Kernel ID` asc), matching Section 8 verbatim.
  6. Verify zero treatment advice and that `docs/plan-explorations.md` (Sections 5 & 6) and `docs/pm/STATUS.md` match the actual round output.
  7. If `FAIL`, fix all findings in one batch (if adding a verified citation to Section 6 post-review, append a brief bracketed note `*(post-review hygiene fix: ...)*` in Section 8 without rewriting the critic's text) and re-run the evaluator until `PASS`.

- **Step 5 — Commit & PR:**
  - Commit all round files on `docs/explorations-round<N>`, push the branch, and open a pull request to `main` summarizing the leads, Devil's Advocate verdicts, new distilled kernels, and evaluator `PASS` result.

### 7.3 Standard Handoff Prompt

Copy-paste prompt to start the next round in any fresh Antigravity or Claude Code session:

> Read `docs/plan-explorations.md` (Sections 5–7), `explorations/INDEX.md`, and `explorations/KERNELS.md`, then execute the next unchecked round end-to-end on branch `docs/explorations-round<N>` following the Step 0–5 runbook (including independent Devil's Advocates, `KERNELS.md` re-sort, matrix update, and Contract Evaluator `PASS`) and open a PR to `main`.
