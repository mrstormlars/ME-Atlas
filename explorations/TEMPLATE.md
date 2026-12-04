> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# [ID]: [Short Descriptive Title]

> **Length limit:** at most 1,500 words in total for the whole file, Section 8 included (check with `wc -w`). Leads `001`–`006` predate this limit and are not rewritten.

| Field | Value |
|---|---|
| **ID** | `NNN` |
| **Title** | [Short title] |
| **Lens** | [Lens 1: Feedback loop / Lens 2: Swanson bridge / Lens 3: Paradox & timescale / Lens 4: Disease analogy] |
| **Cards connected** | [`card-slug-a`](../cards/card-slug-a.yaml), [`card-slug-b`](../cards/card-slug-b.yaml) |
| **Target gap / untested link** | [Specific gap or unlinked/proposed edge between the connected cards] |
| **Created** | YYYY-MM-DD |
| **Status** | `draft` *(updated to `promising` / `early_idea` / `already_known` / `discarded` after Step 3)* |

## 1. Core idea (1 paragraph)

[State the central hypothesis in one tight paragraph: what connects the cards, why it would matter for ME/CFS, and what the key testable prediction is.]

## 2. Proposed mechanistic chain

[Lay out the step-by-step chain, e.g., `A -> X -> Y -> B -> A`. Every arrow must name specific cell types, receptors, enzymes, metabolites, ion channels, or physiological pathways — never generic labels like "inflammation" or "stress" alone.]

- **Step 1 (`A -> X`):** ...
- **Step 2 (`X -> Y`):** ...
- **Step 3 (`Y -> A`):** ...

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence after trigger:** [Explain why this mechanism does not self-resolve once the initial trigger clears.]
- **PEM and timescale plausibility:** [Explain how the kinetics of the proposed mediators match the 12–48 h delayed PEM crash and prolonged recovery.]

## 4. Falsifiable prediction and concrete study design

- **Primary falsifiable prediction:** [Specific, quantitative or directional prediction in ME/CFS patients vs. matched controls or pre/post-exertion.]
- **Concrete study / assay design:** [Cohort definition (e.g., CCC/ICC), sampling timepoints, specific assay/measurement.]
- **Observation that supports the lead:** [What result is consistent with the mechanism.]
- **Observation that refutes the lead:** [What result cleanly falsifies or rules out this mechanism.]

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** [List any existing ME/CFS biobanks, longitudinal cohorts, or omics datasets that already hold relevant samples/variables, or note "None identified".]
- **Trials (`registry/trials.yaml`):** [List any ongoing or registered trials probing this pathway or target, or note "None identified".]

## 6. Literature reality check (verified fetched records)

> Only include PMIDs/DOIs verified inside `cards/` or fetched from PubMed / Europe PMC during this session, with exact title and year.

### 6a. ME/CFS overlap check (has `A + B` or this loop already been studied in ME/CFS?)
- [e.g., `PMID:NNNNNNNN` — *Exact paper title* (YYYY). Brief note on what it did or did not test.]
- [Or: PubMed search `[query]` run YYYY-MM-DD returned N records; none directly test ...]

### 6b. Non-ME/CFS bridge support (do component links exist in human/medical literature?)
- [`A -> X`: `PMID:NNNNNNNN` — *Exact paper title* (YYYY). What it shows.]
- [`X -> B`: `PMID:NNNNNNNN` — *Exact paper title* (YYYY). What it shows.]

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- [List specific unverified physiological assumptions, kinetics estimates, or speculative bridge steps.]

## 8. Devil's Advocate review (independent)

*To be completed in a fresh context after Steps 1 and 2.*

### Strongest objections
- [Pending independent review]

### Handwaving / physiological plausibility check
- [Pending independent review]

### Conflicts with card `contradicts` studies
- [Pending independent review — check `contradicts` entries on all connected `cards/`]

### Status verdict & rationale
- **Verdict:** `pending`
- **Rationale:** [Pending independent review]

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-NNNa` | [Narrowest falsifiable empirical test, if any] | - | - | - | **-** | [Matching resource/trial from `registry/`, or "New study required"] |

- **Biggest falsifying caveat (`K-NNNa`):** [Single observation that cleanly refutes this kernel]
