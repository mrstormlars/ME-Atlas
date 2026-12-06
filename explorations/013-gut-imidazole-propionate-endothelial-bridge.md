> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 013: Gut Microbial Imidazole Propionate (`UrdA`) Bridging Gut Dysbiosis to Endothelial Dysfunction

> **Length limit:** at most 1,500 words in total for the whole file, Section 8 included (check with `wc -w`). Leads `001`–`006` predate this limit and are not rewritten.

| Field | Value |
|---|---|
| **ID** | `013` |
| **Title** | Gut Microbial Imidazole Propionate (`UrdA`) Bridging Gut Dysbiosis to Endothelial Dysfunction |
| **Lens** | Lens 2: Swanson bridge |
| **Cards connected** | [`gut-microbiome`](../cards/gut-microbiome.yaml), [`endothelial-dysfunction`](../cards/endothelial-dysfunction.yaml) |
| **Target gap / untested link** | No causal-map edge links `gut-microbiome` to `endothelial-dysfunction` (both Level 3, uncontested). |
| **Created** | 2026-12-06 |
| **Status** | `early_idea` |

## 1. Core idea (1 paragraph)

Two uncontested Level 3 cards—altered gut microbiome (`pmid:36758522`, `pmid:41387992`) and endothelial dysfunction (`pmid:32154656`, `pmid:33829023`)—lack a tested bridge, and Bergen data showed normal ADMA (`pmid:33829023`). From atherosclerosis research, low-richness dysbiosis enriches bacterial **urocanate reductase (`UrdA`)**, converting histidine into circulating **imidazole propionate (ImP)** (`PMID:33208748`, `PMID:33649331`), which impairs endothelium via **PI3K/AKT–FOXO1** (`PMID:40143816`) and myeloid **I1R / nischarin** (`PMID:40670786`). We predict raised fasting plasma ImP and stool `urdA` in ME/CFS tracking lower FMD/RHI and higher ET-1/VCAM-1/PAI-1.

## 2. Proposed mechanistic chain

- **Step 1 (`gut-microbiome -> UrdA / ImP`):** Depleted *Faecalibacterium prausnitzii*/*Eubacterium rectale* and lower richness (`pmid:36758522`, `pmid:41387992`, `pmid:41006438`) favour a *Bacteroides* 2-like state enriched for **`UrdA`**, raising histidine-to-**ImP** flux (`PMID:33208748`, `PMID:33649331`).
- **Step 2 (`ImP -> PI3K/AKT–FOXO1 & I1R`):** ImP suppresses endothelial **PI3K/AKT**, sustaining **FOXO1** (`PMID:40143816`), and activates myeloid **I1R (nischarin)** (`PMID:40670786`).
- **Step 3 (`PI3K/AKT–FOXO1 / I1R -> endothelial-dysfunction`):** Endothelial AKT loss and myeloid vascular inflammation blunt NO dilation/repair (`PMID:40143816`, `PMID:40670786`), matching lower FMD/RHI/PORH (`pmid:32154656`, `pmid:33829023`), lower nitrites, and raised ET-1/VCAM-1/PAI-1 (`pmid:35317812`, `pmid:36902264`, `pmid:38600563`) without raised ADMA (`pmid:33829023`).

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence after trigger:** Stable low-richness dysbiosis sustains tonic ImP production from dietary histidine; stronger dysbiosis in <4-yr illness (`pmid:36758521`) suggests early-stage or IBS enrichment (`pmid:36758522`).
- **PEM and timescale plausibility:** Both cards have `explains_pem: false`. This is strictly a **resting vascular-tone mechanism**, not a 12–48 h PEM cascade.

## 4. Falsifiable prediction and concrete study design

- **Primary falsifiable prediction:** Fasting plasma **ImP** and stool `urdA` are higher in CCC/ICC ME/CFS than age-, sex-, BMI-, eGFR-, and diet-matched controls, inversely tracking FMD/RHI and positively tracking ET-1/VCAM-1/PAI-1.
- **Concrete study / assay design:** CCC/ICC case–control study (n ≥ 80, stratified <4 yr vs >10 yr and IBS, vs n ≥ 80 sedentary controls): UHPLC-MS/MS plasma ImP (`PMID:40143816`), stool `urdA`/*but*, FMD/RHI, and ET-1/VCAM-1/PAI-1/nitrites, adjusted for HbA1c, eGFR, insulin, and histidine. First gate: banked plasma ImP LC-MS/MS.
- **Supports:** Raised adjusted ImP tracking `urdA` and lower FMD/RHI (or higher ET-1/VCAM-1/PAI-1).
- **Refutes:** Null ImP and `urdA` across strata, or raised ImP uncorrelated with FMD/RHI and endothelial markers.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** **UK ME/CFS Biobank**, **AusME Registry and Biobank**, and **searchMECFS** hold fasting plasma/serum for ImP LC-MS/MS; **mapMECFS** metagenomes enable computational `urdA` screening.
- **Trials (`registry/trials.yaml`):** Observational `NCT06825819` (`RECRUITING`) and completed `NCT06463106` fit ImP add-ons; interventional `NCT06211062` (`RECRUITING`) and `NCT06560554` (`ENROLLING_BY_INVITATION`) are baseline contexts only (no treatment advice).

## 6. Literature reality check (verified fetched records)

> Only include PMIDs/DOIs verified inside `cards/` or fetched from PubMed / Europe PMC during this session, with exact title and year.

### 6a. ME/CFS overlap check (has `A + B` or this loop already been studied in ME/CFS?)
- PubMed search `("myalgic encephalomyelitis"[Title/Abstract] OR "chronic fatigue syndrome"[Title/Abstract]) AND "imidazole propionate"` (2026-12-06): **0 records**.
- PubMed search for ME/CFS + gut microbiome + endothelial dysfunction (2026-12-06): 2 reviews (`PMID:43073989` — *Long COVID, chronic fatigue syndrome, and chronic lyme disease as Post-acute Infection Syndromes (PAIS): a translational synthesis.* (2026); `PMID:40744021` — *Causes of symptoms and symptom persistence in long COVID and myalgic encephalomyelitis/chronic fatigue syndrome.* (2025)); neither tests ImP.

### 6b. Non-ME/CFS bridge support (do component links exist in human/medical literature?)
- `A -> X`: `PMID:33208748` — *Imidazole propionate is increased in diabetes and associated with dietary patterns and altered microbial ecology.* (2020). Human MetaCardis cohort (non-ME/CFS): raised ImP in low richness / *Bacteroides* 2 enterotype.
- `A -> X`: `PMID:33649331` — *Structural characterization of the microbial enzyme urocanate reductase mediating imidazole propionate production.* (2021). Structural/human T2DM study (non-ME/CFS).
- `X -> B`: `PMID:40143816` — *Gut Microbial Metabolite Imidazole Propionate Impairs Endothelial Cell Function and Promotes the Development of Atherosclerosis.* (2025). Human angiography (n=831, non-ME/CFS), *in vitro* HAECs, and *Apoe-/-* mice.
- `X -> B`: `PMID:40670786` — *Imidazole propionate is a driver and therapeutic target in atherosclerosis.* (2025). Two human cohorts (non-ME/CFS) and mice (myeloid I1R/nischarin).

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- Whether ME/CFS microbiomes enrich `urdA`-bearing taxa or *Bacteroides* 2 enterotype is unverified.
- Whether nanomolar ImP in lean, non-diabetic ME/CFS blunts FMD/RHI or elevates ET-1/PAI-1 via FOXO1 is speculative.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **Cardiometabolic mismatch & confounding:** ImP tracks diet, adiposity, insulin resistance, and low eGFR in T2D/atherosclerosis (`PMID:33208748`, `PMID:40143816`, `PMID:40670786`); ME/CFS lacks accelerated atherosclerosis, and fibre (`pmid:41387992`), inactivity, IBS, and eGFR confound both ImP and FMD/RHI.
- **Unshown `urdA` step:** Butyrate loss (`pmid:36758522`, `pmid:41387992`) does not imply *Bacteroides* 2/`urdA` enrichment; diversity loss was IBS-restricted (`pmid:36758522`) or null (`pmid:42351611`), and `pmid:41006438`/`pmid:36758521` are Fukuda-coded.
- **Duration mismatch:** Dysbiosis largely resolved in >10-year illness (`pmid:36758521`), whereas endothelial dysfunction persists in ≥2-year cohorts (`pmid:33829023`, `pmid:36730360`) and affects ~51% (`pmid:32154656`).

### Handwaving / physiological plausibility check
- Pathways are specific and respect `explains_pem: false`, but Steps 2–3 over-extrapolate *in vitro* HAECs and *Apoe-/-* mice (`PMID:40143816`, `PMID:40670786`) to reversible dilation in lean humans.
- Nanomolar ImP may miss PI3K/AKT–FOXO1 or myeloid I1R thresholds and needs luminal histidine/urocanate flux (`PMID:33649331`). Vascular support leans on post-COVID ME/CFS (`pmid:35317812`), reused controls (`pmid:33829023`), and overlapping Barcelona cohorts (`pmid:36902264`, `pmid:38600563`).

### Conflicts with card `contradicts` studies
- Neither card is `contested`. `pmid:37396339` (CCC, n=131 vs 86) contradicts raised resting LBP/sCD14 on `gut-microbiome` without testing ImP/`urdA`.
- On `endothelial-dysfunction`, `pmid:29426834` (Fukuda+PEM, n=24 vs 24) contradicts `pmid:32154656` (null RHI at rest p=0.07, recovery, 18 h post-exercise); `pmid:33671082` showed normal stiffness, and `pmid:33829023` dissociated vascular change from clinical response.

### Status verdict & rationale
- **Verdict:** `early_idea`
- **Rationale:** Untested in ME/CFS (0 PubMed hits) and specific, but lacks ME/CFS `urdA` evidence and over-extrapolates T2D/mouse atherosclerosis. Screen `urdA` first.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-013a` | Screen ME/CFS metagenomes for `urdA`/*Bacteroides* 2 vs controls (<4 yr vs >10 yr, IBS-stratified). | 2 | 2 | 3 | **7** | **mapMECFS**; `pmid:36758522`/`pmid:36758521` |
| `K-013b` | Pair fasting plasma ImP with FMD/RHI and ET-1/VCAM-1/PAI-1/nitrites in CCC/ICC vs sedentary controls, eGFR/BMI/HbA1c/histidine-adjusted (after `K-013a`). | 2 | 1 | 2 | **5** | **UK ME/CFS Biobank**, **AusME**, **searchMECFS**; `NCT06825819` |

- **Biggest falsifying caveat (`K-013a`):** Null `urdA`/*Bacteroides* 2 across IBS and <4-year strata closes the gut-ImP arm.
- **Biggest falsifying caveat (`K-013b`):** Normal adjusted ImP, or ImP uncorrelated with FMD/RHI and ET-1/VCAM-1/PAI-1, refutes the bridge.
