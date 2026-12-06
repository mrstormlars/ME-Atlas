> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 018: Peripheral Circadian Clock–`NAMPT`/NAD+–Kynurenine/AhR Desynchrony Loop

> **Length limit:** at most 1,500 words in total for the whole file, Section 8 included (check with `wc -w`). Leads `001`–`006` predate this limit and are not rewritten.

| Field | Value |
|---|---|
| **ID** | `018` |
| **Title** | Peripheral Circadian Clock–`NAMPT`/NAD+–Kynurenine/AhR Desynchrony Loop |
| **Lens** | Lens 1: Feedback loop |
| **Cards connected** | [`tryptophan-kynurenine-metabolism`](../cards/tryptophan-kynurenine-metabolism.yaml), [`circadian-rhythm-disruption`](../cards/circadian-rhythm-disruption.yaml) |
| **Target gap / untested link** | No ME/CFS study has tested diurnal kynurenine rhythmicity or PBMC co-expression of core clock genes (`ARNTL`/`PER2`/`NR1D1`/`NAMPT`) with `AHR`/`CYP1B1` and kynurenine enzymes. |
| **Created** | 2026-12-06 |
| **Status** | `discarded` |

## 1. Core idea (1 paragraph)

In healthy humans, kynurenine throughput oscillates ~3-fold morning-to-evening, while peripheral clocks (`CLOCK:BMAL1`–`NAMPT`–NAD+–`SIRT1`) require NAD+ cycling and respond to AhR ligands kynurenine (KYN) and kynurenic acid (KYNA). We hypothesize that blunted light–dark amplitude and rhythm fragmentation flatten diurnal kynurenine flux in ME/CFS—explaining discordant single-timepoint ratios (`pmid:34423789`, `pmid:34829952`, `pmid:39302151`, `pmid:40903540`)—while altered KYN/KYNA–AhR and NAD+ shifts dampen leukocyte `ARNTL`/`PER2`/`NR1D1`/`NAMPT` oscillation. The low-barrier test is zero-cost clock-correlation analysis of ME/CFS PBMC RNA-seq paired with draw-time checks in published metabolomics.

## 2. Proposed mechanistic chain

- **Step 1 (`Blunted zeitgebers -> Flattened kynurenine flux`):** Reduced light amplitude and fragmented activity/temperature rhythms (`pmid:42399727`), with peripheral uncoupling (`pmid:8842569`), perturb ~3-fold diurnal kynurenine periodicity (`PMID:5641628`) and sleep-sensitive metabolites (`PMID:41837293`).
- **Step 2 (`Altered KYN/KYNA & indoles -> AhR & NAD+ shifts`):** Shifted KYN/KYNA ratios (`pmid:34829952`, `pmid:40903540`) and stool indoles (`pmid:42325052`) modulate human `AHR` (`CYP1A1`/`CYP1B1`; `PMID:21976023`, `PMID:32818467`), while 3-HK/3-HAA shifts (`pmid:34829952`, `pmid:39302151`) alter de novo NAD+ supply.
- **Step 3 (`AhR/NAD+ -> Dampened CLOCK:BMAL1–NAMPT–SIRT1`):** `CLOCK:BMAL1` drives rhythmic `NAMPT`/NAD+, feeding back via `SIRT1` onto `CLOCK:BMAL1`/`PER2` (`PMID:19286518`), dampening peripheral `ARNTL`/`NR1D1`/`NAMPT` oscillation and destabilizing kynurenine-enzyme timing.

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence after trigger:** Once light/activity flattening and kynurenine remodeling uncouple peripheral clocks from a largely intact central pacemaker (`pmid:9513740`, `pmid:11318826`, `pmid:10606381`), reciprocal NAD+/AhR–clock damping sustains low-amplitude rhythms.
- **PEM and timescale plausibility:** Both cards have `explains_pem: false`. This models **24-hour diurnal/chronic resting desynchrony**, not 12–48 h PEM.

## 4. Falsifiable prediction and concrete study design

- **Primary falsifiable prediction:** (1) ME/CFS PBMC RNA-seq cohorts show reduced coherence in `ARNTL`–`PER1`/`PER2`–`NR1D1`–`DBP`–`NAMPT` and altered `AHR`/`CYP1B1`/`IDO1`/`KMO` covariance; (2) 24-h plasma KYN/KYNA amplitude is blunted/phase-shifted vs activity-matched controls (`pmid:21532961`).
- **Concrete study / assay design:** Stage 1: clock-correlation distance (CCD) on **mapMECFS** PBMC RNA-seq for clock/`AHR`/`NAMPT`/kynurenine genes, plus draw-time stratification of `pmid:40903540`. Stage 2: 24-h q4h plasma LC-MS/MS + PBMC RT-qPCR + 7-day light/actigraphy in n ≥ 25 CCC/ICC vs activity-matched controls.
- **Observation that supports the lead:** Reduced PBMC clock coherence coupled to `NAMPT`/`AHR` shifts (Stage 1), and blunted/phase-shifted 24-h KYN/KYNA amplitude independent of activity (Stage 2).
- **Observation that refutes the lead:** Intact PBMC clock coherence and null `AHR`/`CYP1B1` coupling, or identical 24-h KYN/KYNA amplitude/phase in controls.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** **mapMECFS** enables Stage 1; **UK ME/CFS Biobank**, **AusME Registry and Biobank**, and **searchMECFS** hold PBMCs/plasma if draw timestamps exist.
- **Trials (`registry/trials.yaml`):** Observational `NCT07545499`, `NCT06005246` could host timed kynurenine/clock add-ons; interventional `NCT07798570` overlaps NAD+ only (no treatment advice).

## 6. Literature reality check (verified fetched records)

> Only include PMIDs/DOIs verified inside `cards/` or fetched from PubMed / Europe PMC during this session, with exact title and year.

### 6a. ME/CFS overlap check (has `A + B` or this loop already been studied in ME/CFS?)
- PubMed searches `("ME/CFS" OR "chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("kynurenine" OR "kynurenic acid" OR "tryptophan") AND ("circadian" OR "diurnal" OR "BMAL1" OR "melatonin" OR "clock gene")` (1 unrelated hit) and `("ME/CFS" OR "chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("aryl hydrocarbon receptor" OR "AhR") AND ("kynurenine" OR "circadian" OR "clock")` (**0 hits**), run 2026-12-06, confirm no ME/CFS overlap. `pmid:42325052` found higher stool indoles with null AhR activation.

### 6b. Non-ME/CFS bridge support (do component links exist in human/medical literature?)
- `Circadian -> kynurenine`: `PMID:5641628` — *Circadian periodicity of tryptophan metabolism.* (1968). Healthy humans: ~3-fold higher kynurenine/KYNA at 09:00 vs 21:00.
- `Sleep -> metabolome`: `PMID:41837293` — *Short-term sleep restriction in humans alters diurnal circulating metabolite profiles, including those of microbial origin.* (2026). Healthy human crossover (n=9).
- `KYN/KYNA -> AhR`: `PMID:21976023` — *An endogenous tumour-promoting ligand of the human aryl hydrocarbon receptor.* (2011). Human tumor/cell study; `PMID:32818467` — *IL4I1 Is a Metabolic Immune Checkpoint that Activates the AHR and Promotes Tumor Progression.* (2020). Human/mouse cancer study.
- `Clock <-> NAMPT/NAD+/SIRT1`: `PMID:19286518` — *Circadian control of the NAD+ salvage pathway by CLOCK-SIRT1.* (2009). **Preclinical** (mouse/MEF).

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- Direct AhR–BMAL1 heterodimerization competing with CLOCK was not verified via a fetched paper.
- Whether nanomolar KYN/KYNA shifts alter leukocyte AhR occupancy or NAD+ pools—given `NAMPT` salvage dominance—is unverified.
- Single-timepoint PBMC clock-correlation power for morning-clustered draws is unverified.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **Broken NAD+ stoichiometry:** Leukocyte NAD+ depends on `NAMPT` salvage, not hepatic/renal de novo synthesis; quinolinic acid was null in `pmid:34829952` and 3-HK diverged (`pmid:34829952` higher vs `pmid:39302151` lower).
- **Implausible AhR occupancy and direct null:** `PMID:21976023`/`PMID:32818467` reflect micromolar tumor AhR activation, whereas ME/CFS shows *lower* KYN (`pmid:34829952`) or KYNA (`pmid:34423789`). Critically, `pmid:42325052` found **null AhR activation** by ME/CFS stool cultures despite elevated indoles.
- **Confounded circadian base:** `circadian-rhythm-disruption` is Level 2 (single Barcelona group `pmid:42399727`, unadjusted for age/BMI; `pmid:36902264` adjusted temperature/fragmentation null). Diurnal kynurenine swings (`PMID:5641628`) reflect fasting, meals, sleep (`PMID:41837293`), and cortisol.

### Handwaving / physiological plausibility check
- `PMID:19286518` is mouse/MEF only; AhR–BMAL1 competition is unverified (Section 7).
- Clock-correlation distance (CCD) loses power in morning-clustered biobank draws and is confounded by leukocyte-subset shifts. Citation hygiene is clean (no treatment advice or comment PMIDs), though `pmid:8842569`/`pmid:10606381` are `unverified` and `pmid:12423324`'s null light/melatonin trial is omitted.

### Conflicts with card `contradicts` studies
- **`tryptophan-kynurenine-metabolism` (contested rung 3):** `pmid:39302151` (CCC/ICC/IOM, n=38 vs 24) contradicts `pmid:34829952`/`pmid:40903540` (null Kyn/KA Figure 2c; *lower* 3-HK/3-HAA); `pmid:20384451` (Fukuda, n=33 vs 16) found null TRP/KYN.
- **`circadian-rhythm-disruption`:** All three `contradicts` studies—normal core temperature (`pmid:9513740`, n=7 vs 7; `pmid:11318826`, n=10 vs 10) and activity-matched null sleep/activity (`pmid:21532961`, Fukuda, n=15 vs 15)—plus `pmid:12423324` oppose a primary clock loop.

### Status verdict & rationale
- **Verdict:** `discarded`
- **Rationale:** Both feedback arms (leukocyte de novo NAD+ and physiological AhR activation) are stoichiometrically implausible or contradicted (`pmid:42325052`), linking contested kynurenine ratios (`pmid:39302151`) to an unreplicated, confounded Level-2 circadian card. Only a zero-cost screen is salvageable (parked, Plausibility 1).

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-018a` | Test core-clock coherence (`ARNTL`/`PER2`/`NR1D1`/`DBP`/`NAMPT`) and `AHR`/`CYP1B1` covariance in deconvolved **mapMECFS** PBMC RNA-seq, plus draw-time check of `pmid:40903540` KYNA/KYN. | 2 | 1 | 3 | **6** | **mapMECFS** (PBMC RNA-seq); `pmid:40903540` metadata |

- **Biggest falsifying caveat (`K-018a`):** Intact deconvolved PBMC clock coherence with null `AHR`/`CYP1B1` covariance—or draw-time-invariant KYNA/KYN in `pmid:40903540`—closes this bridge.
