> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 016: Anti-Corticotroph Autoantibodies, Blunted Dynamic HPA Reserve, and Unrestrained Plasmablast Persistence Loop

> **Length limit:** at most 1,500 words in total for the whole file, Section 8 included (check with `wc -w`). Leads `001`–`006` predate this limit and are not rewritten.

| Field | Value |
|---|---|
| **ID** | `016` |
| **Title** | Anti-Corticotroph Autoantibodies, Blunted Dynamic HPA Reserve, and Unrestrained Plasmablast Persistence Loop |
| **Lens** | Lens 1: Feedback loop |
| **Cards connected** | [`autoimmunity-autoantibodies-b-cells`](../cards/autoimmunity-autoantibodies-b-cells.yaml), [`hpa-axis-cortisol`](../cards/hpa-axis-cortisol.yaml) |
| **Target gap / untested link** | `pmid:34254637` links anti-pituitary/anti-hypothalamic IgG to low ACTH/cortisol, but molecular corticotroph antigens and reverse glucocorticoid restraint of plasmablasts are untested. |
| **Created** | 2026-12-06 |
| **Status** | `discarded` |

## 1. Core idea (1 paragraph)

In a post-infectious ME/CFS subgroup, CD20− CD38+ long-lived plasma cells (LLPCs) and plasmablasts secrete IgG against corticotroph/hypothalamic antigens (TPIT, α-enolase, POMC/ACTH, or Rabphilin-3A), blunting stimulated ACTH/cortisol while sparing resting morning cortisol. Because glucocorticoids selectively deplete circulating plasmablasts and plasma cells without depleting CD20+ B cells, blunted dynamic cortisol removes an endocrine brake on antibody-secreting cells, sustaining anti-pituitary IgG after infection clears. The low-barrier test screens banked CCC/ICC sera for defined corticotroph antigens paired with 24-h cortisol and CD19+CD27hiCD38hi plasmablasts.

## 2. Proposed mechanistic chain

- **Step 1 (`Autoantibodies/LLPCs -> Corticotroph suppression`):** CD20− CD38+ LLPCs produce anti-pituitary/anti-hypothalamic IgG (`pmid:34254637`) targeting TPIT, α-enolase, POMC/ACTH, or Rabphilin-3A (`PMID:24434361`, `PMID:33055452`), blunting CRH-stimulated ACTH (`pmid:9669518`, `PMID:15885924`) while sparing resting morning cortisol (`pmid:40713801`, `pmid:11502777`).
- **Step 2 (`Blunted cortisol -> Lost plasmablast brake`):** Glucocorticoid receptor (`NR3C1`) signaling selectively depletes circulating plasmablasts/plasma cells, sparing CD19+/CD20+ B cells (`PMID:30652677`); blunted cortisol weakens this restraint.
- **Step 3 (`Unrestrained plasma cells -> Persistent IgG`):** Spared CD20− CD38+ LLPCs maintain APA/AHA titres—consistent with null RituxME (`pmid:30934066`) vs anti-CD38 daratumumab (`pmid:40703261`)—locking in chronic HPA hyporeactivity.

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence after trigger:** Once infection seeds corticotroph-reactive LLPCs, blunted cortisol peaks weaken endocrine suppression of plasmablasts, preventing humoral extinction after pathogen clearance.
- **PEM and timescale plausibility:** Both cards have `explains_pem: false`. This loop explains **chronicity and acute stress-reserve blunting**, not a 12–48 h delayed PEM cascade.

## 4. Falsifiable prediction and concrete study design

- **Primary falsifiable prediction:** ≥25% of CCC/ICC ME/CFS patients carry ELISA/immunoprecipitation-confirmed IgG to TPIT, α-enolase, POMC/ACTH, or Rabphilin-3A vs controls, tracking lower 24-h urinary cortisol (or stimulated ACTH) and higher CD27hiCD38hi plasmablasts.
- **Concrete study / assay design:** (a) Blinded multiplex ELISA/radioligand screen of banked fasting CCC/ICC sera (n ≥ 100) vs matched healthy and hypophysitis controls; (b) paired PBMC flow cytometry for CD19+CD27hiCD38hi plasmablasts plus ex vivo hydrocortisone suppression of TLR9/IL-21-driven differentiation.
- **Observation that supports the lead:** Molecular corticotroph IgG enrichment in ME/CFS tracking lower dynamic/24-h cortisol and impaired physiological cortisol suppression of plasmablasts.
- **Observation that refutes the lead:** Null IgG across all candidate pituitary antigens in n ≥ 100 CCC/ICC sera, or normal/reduced plasmablasts (`pmid:23480187`) with intact cortisol suppression.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** **UK ME/CFS Biobank**, **AusME Registry and Biobank**, and **searchMECFS** hold sera/PBMCs; **mapMECFS** supports paired steroid/autoantibody lookups.
- **Trials (`registry/trials.yaml`):** Observational `NCT07529197`, `NCT06005246`, and `NCT05778006` (`RECRUITING`) could host baseline assays. Interventional `NCT07724834` (CD19 depletion) and `NCT06952413` (rituximab) are mechanistic comparators only (no treatment advice).

## 6. Literature reality check (verified fetched records)

> Only include PMIDs/DOIs verified inside `cards/` or fetched from PubMed / Europe PMC during this session, with exact title and year.

### 6a. ME/CFS overlap check (has `A + B` or this loop already been studied in ME/CFS?)
- PubMed search `("ME/CFS" OR "chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("antipituitary" OR "anti-pituitary" OR "antihypothalamic" OR "anti-hypothalamic" OR "corticotroph" OR "POMC" OR "CRHR1" OR "anti-ACTH")` (2026-12-06): 5 hits (`pmid:34254637` immunofluorescence only; no molecular antigen replication).
- `PMID:15885924` — *Chronic ACTH autoantibodies are a significant pathological factor in the disruption of the hypothalamic-pituitary-adrenal axis in chronic fatigue syndrome, anorexia nervosa and major depression.* (2005). Hypothesis paper only; no patient data.

### 6b. Non-ME/CFS bridge support (do component links exist in human/medical literature?)
- `Autoantibodies -> HPA`: `PMID:24434361` — *Diagnosis and classification of autoimmune hypophysitis.* (2014). Human review naming α-enolase, PGSF1/2, TPIT (low specificity).
- `Autoantibodies -> HPA`: `PMID:33055452` — *Anti-pituitary antibodies as a marker of autoimmunity in pituitary glands.* (2020). Human review noting Rabphilin-3A.
- `Glucocorticoids -> plasmablasts`: `PMID:30652677` — *Effects of glucocorticoids on B-cell subpopulations in patients with IgG4-related disease.* (2019). Non-ME/CFS human cohort (n=50 IgG4-RD, 20 controls): pharmacological glucocorticoids depleted plasmablasts/plasma cells, sparing CD19+/CD20+ B cells.

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- Whether physiological cortisol pulses—versus pharmacological glucocorticoids—meaningfully restrain human plasmablast/LLPC survival in vivo is unverified.
- Whether antibodies to intracellular targets (TPIT, α-enolase) are pathogenic versus bystander markers of T-cell hypophysitis is speculative.
- Whether REAP single-domain libraries missed conformational pituitary epitopes is unverified.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **Broken reverse arm:** `PMID:30652677` used *pharmacological* steroids in IgG4-RD; extrapolating to mild subclinical cortisol blunting (normal basal cortisol, `pmid:40713801`) fails, and ME/CFS shows *fewer* (`pmid:23480187`) or unchanged (`pmid:26646713`) plasmablasts.
- **Unreplicated, non-selective signal:** `pmid:34254637` (n=30 women vs 25) used immunofluorescence without molecular confirmation, unspecified basal/stimulated timing, and lowered GH/IGF-1 (pan-pituitary).
- **Citation drift:** Step 1 pairs data-free `PMID:15885924` with `pmid:9669518` (n=14, CDC_unspecified) and omits `pmid:11502777`'s normal CRH-ACTH.

### Handwaving / physiological plausibility check
- **Intracellular/anatomical mismatch:** TPIT (nuclear), α-enolase (cytosolic, low specificity, `PMID:24434361`), and Rabphilin-3A (vesicular, posterior pituitary) are inaccessible to IgG across intact corticotrophs—bystander markers, not blockers.
- **LLPC contradiction:** Bone-marrow CD20− CD38+ LLPCs are glucocorticoid-resistant, so blunted cortisol cannot sustain them. Weighting uncontrolled daratumumab (`pmid:40703261`, n=10) over RituxME (`pmid:30934066`, n=151) is premature; CD38 also depletes NK/T cells.

### Conflicts with card `contradicts` studies
- Both cards are Level 2, **contested at rung 2**.
- `autoimmunity-autoantibodies-b-cells`: `pmid:40141440` (CCC; REAP n=95 vs 69, 6,183 proteins; Luminex n=59 vs 44) null (contests rung 2); `pmid:30934066` (CCC, n=151) rituximab null.
- `hpa-axis-cortisol`: `pmid:11502777` (n=37 vs 28; contests rung 2) normal CRH/insulin/d-fenfluramine ACTH, higher basal cortisol; `pmid:10594524` (n=20 vs 20) null 1 µg ACTH; `pmid:40713801` (CCC, n=24 vs 24) null morning cortisol; `pmid:12829200` (Fukuda, n=80) null hydrocortisone/fludrocortisone RCT (`pmid:9757853` null primary, P=.31).

### Status verdict & rationale
- **Verdict:** `discarded`
- **Rationale:** The cortisol-to-plasmablast/LLPC loop is physiologically implausible and inverted against ME/CFS B-cell data (`pmid:23480187`); the forward arm collides with all six `contradicts` studies across two contested Level-2 cards. Only a narrow `pmid:34254637` replication survives (parked).

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-016a` | Blinded pituitary immunofluorescence + molecular IgG (TPIT, α-enolase, POMC/ACTH, Rabphilin-3A) in banked CCC/ICC sera (n≥100) vs matched/hypophysitis controls, paired with 24-h cortisol/ACTH. | 2 | 1 | 2 | **5** | **UK ME/CFS Biobank**, **AusME**, **searchMECFS**; `NCT07529197`/`NCT06005246`/`NCT05778006` |

- **Biggest falsifying caveat (`K-016a`):** Null immunofluorescence and molecular IgG in blinded CCC/ICC sera (reactive hypophysitis controls) closes `pmid:34254637`.
