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
  - **Novelty 3 check:** Any kernel the Devil's Advocate scores Novelty 3 gets an independent "already tested?" search by a fresh agent that sees only the kernel text: PubMed and Europe PMC, preprints included (Europe PMC `SRC:PPR`), plus the named cohort's or resource's own publications, with each query, date and hit count recorded. On a hit the kernel is marked `already_known` with the fetched record (no brief), or its Novelty is lowered with the reason recorded.

## 5. Roadmap

Rounds 3–10 are **paused** (`docs/pm/DECISIONS.md` 2026-12-04, "Exploration track: depth before breadth"). The track goes deep on the top kernels first and then waits for an outside response.

- [x] **Setup:** Directory structure, template, 3–9 kernel triage scale, `KERNELS.md` (PR #132)
- [x] **Round 1 — Lens 1 (Feedback loops):** Leads `001`–`003`, 9 cards covered, 5 kernels (PR #132)
- [x] **Round 2 — Lens 2 (Swanson bridges):** Leads `004`–`006`, 6 new cards covered, 5 new kernels, first `discarded` lead (PR #133)
- [x] **Deep check of `K-003a`, `K-005a`, `K-003b` (done 2026-12-04):** independent "already tested?" search per kernel (PubMed, Europe PMC with preprints, the named cohort's own publications), mechanical PMID check, and a researcher brief of at most 600 words for each kernel that stands. All three are `stands`; briefs written. Files are under `explorations/briefs/` (`deep-check-2026-12-04.md`, `K-003a.md`, `K-005a.md`, `K-003b.md`). This supersedes the former Round 10 deep-dive.
- [x] **Lens 3 round (done 2026-12-06):** run under the ruling in `docs/pm/DECISIONS.md` 2026-12-06, "One Lens 3 round before the briefs are posted". Leads `007`–`009`; verdicts 2 `early_idea`, 1 `discarded`, none `promising`. Kernels `K-007a`, `K-008a`, `K-009a` and `K-009b` are ranked; `K-008b` is parked (Plausibility 1). No new kernel scored Novelty 3, so no "already tested?" search was required. Branch `docs/explorations-lens3`.
- [x] **Lens 4 round (done 2026-12-06):** run under the ruling in `docs/pm/DECISIONS.md` 2026-12-06, "Exploration track unparked for Lens 4 trial". Leads `010`–`012`; verdicts `2 early_idea`, `1 discarded`, none `promising`. Kernels `K-010a` and `K-011a` are ranked; `K-011b` and `K-012a` are parked (Plausibility 1). No new kernel scored Novelty 3, so no "already tested?" search was required. Branch `docs/explorations-round4`.
- [x] **Round 5 — Lens 2 on strong uncovered cards (done 2026-12-06):** run under the ruling in `docs/pm/DECISIONS.md` (2026-12-06, "Selective Lens 2 and Lens 1 rounds on strong uncovered cards"). Leads `013`–`015`; verdicts `2 early_idea`, `1 discarded`, none `promising`; kernels `K-013a` (7/9, Rank 4) and `K-014a` (6/9) ranked; `K-013b` and `K-015a` parked (Plausibility 1); 0 Novelty 3 kernels, so no "already tested?" search was required. Branch `docs/explorations-round5`.
- [x] **Round 6 — Lens 1 on strong uncovered cards (done 2026-12-06):** run under the ruling in `docs/pm/DECISIONS.md` (2026-12-06, "Selective Lens 2 and Lens 1 rounds on strong uncovered cards"). Leads `016`–`018`; verdicts `3 discarded`, none `promising`; kernel `K-017a` (7/9, Rank 5) ranked; `K-016a`, `K-017b`, and `K-018a` parked (Plausibility 1); 0 Novelty 3 kernels, so no "already tested?" search was required. Branch `docs/explorations-round6`.
- [ ] **Outside-response checkpoint (founder decision, pending):** The founder chooses whether, and to whom, the briefs are shown. The response decides whether the track continues. Rounds are not started before this ruling.
- [ ] **After the checkpoint, optional:** All four lenses have now been tried once (Lenses 1–4). Next, the founder compares yields across all four lenses and decides whether to apply the best-performing lens selectively to remaining uncovered cards. There is no coverage requirement.
- Paused, not scheduled (former Rounds 3–9: remaining untouched cards under Lens 2, Lens 3, Lens 4, and expansions of Lenses 1–4 across the cards).

## 6. Card × Lens Record (20 × 4)

This matrix records which cards each lead touched. It is a record, not a target: no round is run to fill cells, and empty cells are not a to-do list. Step 3 of a round may still record the cells it covered.

**Cell legend:**
- `NNN` — Covered by lead `NNN` (e.g., `001`)
- `NNN (discarded)` — Covered by lead `NNN` and assigned status `discarded` (do not repeat the same mechanism)
- `—` — Not yet covered
- `n/a (<reason>)` — Deliberately skipped when a lens is structurally ill-suited to that card (e.g., germline `inherited-genetic-risk` or past `infection-trigger` inside a 12–48 h acute PEM kinetic mechanism), rather than forcing handwaving

| Card slug | Layer | Lens 1 (Loops) | Lens 2 (Swanson) | Lens 3 (Paradox) | Lens 4 (Analogy) |
|---|---|---|---|---|---|
| `autoimmunity-autoantibodies-b-cells` | `mechanism` | 016 (discarded) | — | — | 011 |
| `autonomic-imbalance` | `dysfunction` | 002 | — | 007, 008 | 011 |
| `brain-and-brainstem-mri-changes` | `dysfunction` | 017 (discarded) | 005 | — | — |
| `circadian-rhythm-disruption` | `dysfunction` | 018 (discarded) | 006 | 009 (discarded) | — |
| `endothelial-dysfunction` | `dysfunction` | 001 | 013 | — | 010 |
| `gut-microbiome` | `mechanism` | 002 | 013 | — | — |
| `herpesvirus-reactivation` | `mechanism` | 003 | 014 | — | — |
| `hpa-axis-cortisol` | `dysfunction` | 016 (discarded) | 004 (discarded) | — | — |
| `immune-cell-gene-expression` | `dysfunction` | 003 | — | — | 011, 012 (discarded) |
| `impaired-energy-production-after-exertion` | `dysfunction` | 001 | — | 008, 009 (discarded) | 012 (discarded) |
| `infection-trigger` | `trigger` | — | 015 (discarded) | — | 012 (discarded) |
| `inherited-genetic-risk` | `predisposition` | — | 005 | — | 010 |
| `mast-cell-activation` | `dysfunction` | — | — | — | 010 |
| `neuroinflammation` | `dysfunction` | 002 | 014 | — | — |
| `orthostatic-intolerance-cerebral-blood-flow` | `dysfunction` | 017 (discarded) | 006 | 007 | 010 |
| `oxidative-nitrosative-stress` | `dysfunction` | 001 | 015 (discarded) | — | — |
| `persistent-enterovirus-infection` | `mechanism` | — | — | — | 012 (discarded) |
| `reduced-nk-cell-function` | `dysfunction` | 003 | — | — | — |
| `small-fibre-neuropathy` | `dysfunction` | — | — | — | 011 |
| `tryptophan-kynurenine-metabolism` | `dysfunction` | 018 (discarded) | 004 (discarded) | — | — |

## 7. Tool-Agnostic Runbook (Antigravity & Claude Code)

Any fresh session in either Antigravity or Claude Code can execute a round using this section alone, without prior chat history. Rounds are paused until the founder's ruling after the outside response (Section 5); do not start one before that.

### 7.1 Role & Platform Mapping

| Role | Purpose | Antigravity (`invoke_subagent`, per `docs/pm/DECISIONS.md` 2026-12-04) | Claude Code (`Agent` / `Task` tool, fresh isolated subagent per role) |
|---|---|---|---|
| **Orchestrator** | Selects next unchecked round, coordinates steps, enforces boundaries, opens PR | Main session (founder-selected model) | Main session (`opus`) |
| **Drafter** | Drafts 3 non-overlapping leads (`Steps 1 & 2` of funnel) with live PubMed & registry checks | `inherit` (never `pro` unless founder explicitly requests it) | `opus` |
| **Devil's Advocate** *(1 fresh read-only agent per lead)* | Independently falsifies 1 lead against `cards/`, writes Section 8 & 3–9 kernel scores | `inherit` (3 parallel read-only subagents) | `opus` (3 parallel read-only subagents) |
| **Novelty-3 searcher** *(1 fresh agent per Novelty 3 kernel)* | Independent "already tested?" search seeing only the kernel text; records queries, dates, hit counts | `inherit` | `opus` |
| **Worker / Integrator** | Integrates verbatim Section 8, updates `INDEX.md`, re-sorts `KERNELS.md`, updates roadmap/matrix & `STATUS.md` | `flash` | `sonnet` |
| **Contract Evaluator** | Fresh-context audit of diff scope, citations, arithmetic, sorting, and rules (`PASS` / `FAIL`) | `inherit` | `opus` |

### 7.2 Step-by-Step Round Checklist (Steps 0–5)

- **Step 0 — Orient & branch:**
  1. Read `docs/plan-explorations.md` (Section 5 for the founder's current ruling on which round, if any, to run; Section 6 for cells already covered), `explorations/INDEX.md`, and `explorations/KERNELS.md`.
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
     - Length: a lead file is at most 1,500 words in total, Section 8 included (check with `wc -w`); leads `001`–`006` predate this limit and are not rewritten.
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

  4. **Novelty 3 check:** For every kernel scored Novelty 3, the orchestrator starts a fresh agent that is given only the kernel text (not the lead file or its rationale). It searches PubMed and Europe PMC, preprints included (`SRC:PPR`), and the named cohort's or resource's own publications, recording each query, date and hit count. On a hit the kernel is marked `already_known` with the fetched record (no brief), or its Novelty is lowered with the reason recorded.

- **Step 3 — Integration (Worker / Integrator, fast/medium tier):**
  1. Update each lead's metadata `Status` and replace Section 8 verbatim (do **not** alter Sections 1–7).
  2. Append the 3 new rows to `explorations/INDEX.md` with relative title links, lens, exact card slugs, status, and summary.
  3. Merge new kernels into `explorations/KERNELS.md` and re-sort **only the ranked table** (Plausibility ≥ 2) strictly descending by `Total`, tie-break `Plaus.` (desc) -> `Novelty` (desc) -> `Kernel ID` (asc), renumbering Rank `1..N` and ordering the ranked rationale bullets in the same order. A kernel with Plausibility 1 goes into the unranked "Parked kernels (Plausibility 1)" table, with its bullet under the parked sub-heading. Preserve existing rows/bullets verbatim.
  4. Record the round in Section 5 and the cells it covered in Section 6 of `docs/plan-explorations.md`.
  5. Update priority 3 in `docs/pm/STATUS.md` with the round number, branch, verdicts, and updated `KERNELS.md` counts.

- **Step 4 — Independent Contract Evaluation (Contract Evaluator, fresh subagent, heavy tier):**
  1. Verify branch (`docs/explorations-round<N>`) and watertight boundary: **zero** touches to `cards/`, `drafts/`, `src/`, `tests/`, `content/`, `translations/`, `.github/`, or `data/` (especially `data/cache/pubmed/`).
  2. Verify all `../cards/<slug>.yaml` paths and relative Markdown links across new leads, `INDEX.md`, and `KERNELS.md`.
  3. Exhaustively audit every PMID across all new leads + `INDEX.md` + `KERNELS.md`: every non-card PMID appears in Section 6 with full verbatim title + 4-digit year; 0 PMIDs and 0 bare 7–9 digit numbers appear in Section 7.
  4. Verify all NCT IDs and resource names against `registry/trials.yaml` and `registry/resources.yaml`.
  5. Verify `KERNELS.md` arithmetic (`Novelty + Plaus. + Testab. = Total`), that the ranked table holds only Plausibility ≥ 2 kernels in exact tie-break sort order (`Total` desc -> `Plaus.` desc -> `Novelty` desc -> `Kernel ID` asc) and every Plausibility 1 kernel is in the parked table, matching Section 8 verbatim. Verify every Novelty 3 kernel has a recorded "already tested?" search. Verify the lead is at most 1,500 words (`wc -w`).
  6. Verify zero treatment advice and that `docs/plan-explorations.md` (Sections 5 & 6) and `docs/pm/STATUS.md` match the actual round output.
  7. If `FAIL`, fix all findings in one batch (if adding a verified citation to Section 6 post-review, append a brief bracketed note `*(post-review hygiene fix: ...)*` in Section 8 without rewriting the critic's text) and re-run the evaluator until `PASS`.

- **Step 5 — Commit & PR:**
  - Commit all round files on `docs/explorations-round<N>`, push the branch, and open a pull request to `main` summarizing the leads, Devil's Advocate verdicts, new distilled kernels, and evaluator `PASS` result.

### 7.3 Standard Handoff Prompt

Rounds are paused until the founder's ruling after the outside response (Section 5; `docs/pm/DECISIONS.md` 2026-12-04). Do not start round 3 or any later round from this prompt. When the founder has ruled that a round may run, name the round and lens in the prompt:

> Read `docs/plan-explorations.md` (Sections 5–7), `explorations/INDEX.md`, and `explorations/KERNELS.md`. The founder has ruled that round `<N>` (lens `<L>`) may run. Execute only that round end-to-end on branch `docs/explorations-round<N>` following the Step 0–5 runbook (including independent Devil's Advocates, the Novelty 3 check, `KERNELS.md` re-sort, matrix record, and Contract Evaluator `PASS`) and open a PR to `main`. If no such ruling is named here, stop and ask.
