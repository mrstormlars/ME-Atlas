> [!WARNING]
> **Exploratory research leads only — not graded evidence.**
> Nothing in `explorations/` is audited, reviewed by medical experts, or published on the ME Atlas website. Leads here are **never** cited as evidence in `cards/` or `drafts/`, and **never** constitute medical or treatment advice.

# ME Atlas — Explorations

This directory holds structured, speculative cross-hypothesis research leads generated to surface concrete, falsifiable connections across ME Atlas's published evidence cards (`cards/`). See [`docs/plan-explorations.md`](../docs/plan-explorations.md) for the full design and pilot scope.

## Folder Layout

- [`INDEX.md`](INDEX.md) — Summary table and status overview of all leads.
- [`KERNELS.md`](KERNELS.md) — Internal triage index (3–9 scale) of distilled, testable research kernels extracted by the Devil's Advocate: a ranked table (Plausibility ≥ 2) and a parked table (Plausibility 1).
- `briefs/` — The deep check and short researcher briefs for the top kernels.
- [`TEMPLATE.md`](TEMPLATE.md) — Standard template required for every lead. A lead file is at most 1,500 words in total, Section 8 included (check with `wc -w`); leads `001`–`006` predate this limit and are not rewritten.
- `NNN-short-slug.md` — Individual exploration lead files (e.g., `001-example-loop.md`).

## Status Labels

Every lead receives a status from an independent Devil's Advocate review in a fresh context:

- `promising` — Specific mechanism, consistent with card `contradicts` studies and basic physiology, and yields a sharp, falsifiable test.
- `early_idea` — Plausible direction, but mechanistic links or test feasibility remain incomplete.
- `already_known` — The core connection is already directly tested or published in ME/CFS literature.
- `discarded` — Contradicted by published studies, physiologically implausible, or relies on vague handwaving.

## Core Rules

### 1. Anti-Handwaving Rule
Generic labels such as "inflammation", "immune dysregulation", "oxidative stress", or "autonomic imbalance" cannot stand on their own. Every causal step must name specific cell types, receptors, enzymes, metabolites, pathways, or measurable physiological parameters.

### 2. Citation Discipline
- **Verified records only:** Every PMID or DOI cited as literature support must either be verified inside an existing file in `cards/` or fetched directly from PubMed / Europe PMC in the session (with exact title and year).
- **Explicit unverified section:** All mechanistic reasoning drawn from general biomedical knowledge without a fetched record in the session must be isolated in Section 7 (*Unverified general medical knowledge & speculative reasoning*). Never fabricate or guess a PMID, sample size, or study result.

### 3. No Treatment Advice
Leads describe biological mechanisms, testable predictions, and observational or experimental assays — never treatment recommendations, drugs to try, or clinical advice.

## Three-Step Workflow

1. **Constrained Creative Draft:** Draft the lead using `TEMPLATE.md`, naming exact `cards/` slugs, specific mediators, a falsifiable prediction, and overlaps with `registry/resources.yaml` and `registry/trials.yaml`.
2. **Lightweight PubMed Reality Check:** Check PubMed for (a) existing ME/CFS studies on the proposed combination and (b) non-ME/CFS human/medical support for the intermediate steps, recording only fetched PMIDs/DOIs.
3. **Independent Devil's Advocate Review:** A fresh reviewer context (without seeing the drafting rationale) tries to falsify the lead, checks `contradicts` entries on the connected cards, flags handwaving or implausible timescales, assigns the status label, and extracts any salvageable distilled kernels onto the internal triage scale (`KERNELS.md`). Additionally, any kernel the Devil's Advocate scores Novelty 3 gets an independent "already tested?" search by a fresh agent that sees only the kernel text: PubMed and Europe PMC, preprints included (Europe PMC `SRC:PPR`), plus the named cohort's or resource's own publications, with each query, date and hit count recorded. On a hit the kernel is marked `already_known` with the fetched record (no brief), or its Novelty is lowered with the reason recorded.

## Kernel Triage Scale (3–9, Internal Only)

When a lead yields concrete, narrower empirical tests that survive initial falsification better than the full speculative loop, the independent Devil's Advocate distills them into [`KERNELS.md`](KERNELS.md) and scores each on three 1–3 criteria (summed **3–9**):

- **Novelty & specificity (1–3)** — How new and sharply specified the test is relative to existing ME/CFS literature.
- **Plausibility against cards (1–3)** — Compatibility with `cards/` evidence (including `contradicts` studies) and human physiology.
- **Testability & low barrier (1–3)** — Practical barrier to testing (`3` = existing biobank/GWAS lookup or add-on to an ongoing trial; `1` = costly new provocation study).

**Important distinction:** The 3–9 kernel score is **internal exploration triage only**—it prioritizes which unverified test ideas are cheapest and sharpest to check first, and is **never** scientific evidence grading (which is strictly governed by the evidence ladder in `cards/`). Only the independent Devil's Advocate assigns kernel scores, never the drafter.

## Running the Next Round

See [`docs/plan-explorations.md`](../docs/plan-explorations.md) for the roadmap (Section 5), the 20 × 4 Card × Lens record of what each lead touched (Section 6), and the tool-agnostic runbook for both **Antigravity** and **Claude Code** (Section 7).

Rounds are paused until the founder's ruling after the outside response (`docs/plan-explorations.md` Section 5; `docs/pm/DECISIONS.md` 2026-12-04). Do not start round 3 or any later round on your own. Once the founder has ruled that a round may run, paste, naming the round and lens:

> Read `docs/plan-explorations.md` (Sections 5–7), `explorations/INDEX.md`, and `explorations/KERNELS.md`. The founder has ruled that round `<N>` (lens `<L>`) may run. Execute only that round on branch `docs/explorations-round<N>` following the Step 0–5 runbook and open a PR to `main`. If no such ruling is named here, stop and ask.
