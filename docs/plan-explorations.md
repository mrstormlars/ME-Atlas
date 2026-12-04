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

## 5. Pilot Scope and Stop/Go Criteria

- **Pilot scope:** Run **3 manual leads under Lens 1** first (`explorations/001-*.md` to `003-*.md`), using the template in `explorations/TEMPLATE.md` and listing them in `explorations/INDEX.md` and their distilled testable kernels in `explorations/KERNELS.md`.
- **Out of scope for the pilot:** Any edits to `cards/`, `drafts/`, `src/`, or the static site; permanent `.claude/agents/` definitions; automated scripts or Python pipeline tooling.
- **Stop/Go criteria:** After the 3 pilot leads pass through the 3-step funnel, the founder reviews them against one question: *are these leads sharp, non-obvious, and concrete enough that a specialist researcher would find them worth reading or testing?*
  - **Go:** Expand to Lenses 2–4 and decide whether lightweight helper commands or dedicated agent prompts are justified.
  - **Stop / Revise:** Tighten the constraints (or pause the track) before investing in further leads or tooling.

## 6. Model Tier Convention

Per `docs/pm/DECISIONS.md` (2026-12-04):
- **`inherit`** (founder-selected heavy model): Exploration drafter (Step 1 + Step 2) and independent Devil's Advocate reviewer (Step 3), so cross-disciplinary biomedical judgement and sceptical critique use the top tier chosen in the main session.
- **`flash`**: Routine file scaffolding, indexing, and non-judgemental formatting work.
