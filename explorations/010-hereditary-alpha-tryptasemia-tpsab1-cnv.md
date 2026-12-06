> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 010: Hereditary Alpha-Tryptasemia (*TPSAB1* Copy-Number Gain) as a Multi-Marker Analogy

| Field | Value |
|---|---|
| **ID** | `010` |
| **Title** | Hereditary alpha-tryptasemia (*TPSAB1* copy-number gain) as a multi-marker analogy |
| **Lens** | Lens 4: Disease analogy |
| **Cards connected** | [`inherited-genetic-risk`](../cards/inherited-genetic-risk.yaml), [`mast-cell-activation`](../cards/mast-cell-activation.yaml), [`orthostatic-intolerance-cerebral-blood-flow`](../cards/orthostatic-intolerance-cerebral-blood-flow.yaml), [`endothelial-dysfunction`](../cards/endothelial-dysfunction.yaml) |
| **Target gap / untested link** | Standard ME/CFS SNP GWAS (`pmid:35318112`, `pmid:42015188`) cannot resolve tandem *TPSAB1* copy-number variation (CNV), and no controlled ME/CFS study has measured basal serum tryptase (BST) or *TPSAB1* CNV despite clinical mast-cell–orthostatic overlap (`pmid:41300853`). |
| **Created** | 2026-12-06 |
| **Status** | `early_idea` |

## 1. Core idea (1 paragraph)

Hereditary alpha-tryptasemia (HαT)—an autosomal-dominant germline duplication or triplication of *TPSAB1* (16p13.3) encoding α-tryptase (`PMID:27749843`)—spans four ME Atlas cards: inherited risk (`inherited-genetic-risk`, L2), mast-cell activation (`mast-cell-activation`, L1; zero controlled tryptase studies), orthostatic intolerance (`orthostatic-intolerance-cerebral-blood-flow`, L2; `pmid:41300853` linked clinical mast-cell activation to tilt-confirmed orthostatic intolerance, 70.3% vs 49.7%), and endothelial reactivity (`endothelial-dysfunction`, L3). Because *TPSAB1*/*TPSB2* form a high-homology tandem duplication invisible to standard SNP arrays, GWAS misses HαT. Importing HαT's **droplet digital PCR (ddPCR) *TPSAB1* copy-number assay** plus **basal serum tryptase (BST)** (`PMID:42292655`) tests whether germline *TPSAB1* gain drives an orthostatic/mast-cell ME/CFS subset or matches the 4–7.5% population rate (`PMID:34174297`).

## 2. Proposed mechanistic chain

`germline TPSAB1 CNV -> constitutive pro-α-tryptase (BST ≥ 8 μg/L) + 2α:2β-tryptase heterotetramers -> ADGRE2 (EMR2) cleavage on mast cells & PAR2 activation on endothelium/smooth muscle/neurons -> microvascular dysregulation & orthostatic venous pooling`

- **Step 1 (germline CNV):** Extra *TPSAB1* copies raise BST (≥8 μg/L) and form α/β-tryptase heterotetramers (`PMID:27749843`, `PMID:31337736`).
- **Step 2 (non-IgE cleavage):** Unlike β-homotetramers, α/β-tryptase heterotetramers cleave mast-cell **ADGRE2 (EMR2)**—lowering mechanical degranulation thresholds without elevated IgE (`pmid:11570618`)—and activate **PAR2** on endothelium, smooth muscle, and neurons (`PMID:31337736`).
- **Step 3 (neurovascular convergence):** PAR2 activation and mast-cell vasodilators amplify venous pooling and endothelial tone loss (`pmid:32154656`, `pmid:33829023`, `pmid:32140630`).

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence:** Germline *TPSAB1* CNV is lifelong, acting as a constitutive susceptibility modifier unmasked by acute triggers without clonal mastocytosis (`KIT D816V` negative).
- **PEM scope:** All four cards carry `explains_pem: false`. Germline *TPSAB1* CNV and resting BST target **baseline orthostatic, microvascular, and mast-cell subgroups**, not a 12–48 h delayed PEM cascade.

## 4. Falsifiable prediction and concrete study design

- **Primary prediction:** Germline *TPSAB1* α-tryptase gain (HαT+) and BST ≥ 8 μg/L are enriched in CCC/IOM ME/CFS vs same-pipeline controls, specifically in tilt/stand-confirmed orthostatic intolerance or clinical mast-cell activation (`pmid:41300853`), independent of `KIT D816V`.
- **Concrete design:** **(i)** Run validated **TPSAB1 ddPCR** (`PMID:42292655`) on archived germline DNA from n ≥ 1,000 CCC/IOM ME/CFS cases (stratified by orthostatic intolerance) vs ancestry-matched same-pipeline controls; **(ii)** in n ≥ 100 CCC/ICC cases and 100 controls, pair *TPSAB1*/`KIT D816V` ddPCR with fasting **BST**, tilt/stand testing, and RHI/FMD.
- **Supports:** HαT prevalence exceeds population background (~5–7%) in ME/CFS overall or the orthostatic stratum (≥12–15%), with BST ≥ 8 μg/L tracking orthostatic hypoperfusion or lower RHI.
- **Refutes:** HαT prevalence matches the 4–7.5% population rate (`PMID:34174297`), or HαT+ ME/CFS patients show equal/milder objective autonomic/endothelial deficits than HαT− (`PMID:41265079`).

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** **DecodeME** (archived saliva DNA + phenotypes for *TPSAB1* ddPCR with same-pipeline controls); **UK ME/CFS Biobank**, **AusME Registry and Biobank**, and **searchMECFS** (blood/serum for paired ddPCR + BST).
- **Trials (`registry/trials.yaml`):** None targeting *TPSAB1*/tryptase. `NCT07963735` (observational, autonomic function in CFS, `NOT_YET_RECRUITING`) could host a blood/DNA add-on.

## 6. Literature reality check (verified fetched records)

### 6a. ME/CFS overlap check
PubMed searches run 2026-12-06: `(chronic fatigue syndrome[tiab] OR myalgic encephalomyelitis[tiab])` plus `(TPSAB1[tiab] OR "alpha-tryptasemia"[tiab] OR "hereditary alpha tryptasemia"[tiab])` returned 1 record (`PMID:38291116` — *Mismatch between subjective and objective dysautonomia* (2024), retrospective autonomic-lab correlation study without a controlled ME/CFS *TPSAB1* prevalence test); plus `"basal serum tryptase"[tiab]` returned 0 records.

### 6b. Non-ME/CFS bridge support
- **Human HαT cohorts & ddPCR (non-ME/CFS):** `PMID:27749843` — *Elevated basal serum tryptase identifies a multisystem disorder associated with increased TPSAB1 copy number* (2016); `PMID:42292655` — *Extended multisystem manifestations of hereditary α-tryptasemia in an allergy center cohort* (2026).
- **Human biochemical mechanism (ex vivo human mast cells / recombinant tryptase; non-ME/CFS):** `PMID:31337736` — *Impact of naturally forming human α/β-tryptase heterotetramers in the pathogenesis of hereditary α-tryptasemia* (2019).
- **Non-ME/CFS null / caveat records:** `PMID:34174297` — *Hereditary alpha tryptasemia is not associated with specific clinical phenotypes* (2022) (7.5% in random biorepository; referral-bias caveat); `PMID:41265079` — *Autonomic function testing and symptom severity in patients with suspected mast cell activation disorders* (2025) (lower objective autonomic severity in HαT).

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- That DecodeME SNP arrays cannot impute *TPSAB1* copy number due to 16p13.3 tandem-duplication homology.
- That endothelial PAR2 activation by α/β-tryptase heterotetramers shifts brachial FMD, finger RHI, or endothelin-1 in vivo in the direction recorded on `endothelial-dysfunction`.
- Whether acute infection converts asymptomatic HαT carriers into chronic orthostatic-intolerant ME/CFS.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **Referral bias & null/inverted HαT phenotypes:** Unselected biorepository HαT prevalence is 7.5% without specific clinical phenotypes (`PMID:34174297`), and HαT+ suspected-MCAD patients had *lower* objective autonomic severity (`PMID:41265079`). Even 12–15% enrichment caps attributable fraction at ~5–8%.
- **Circular clinical anchor:** `mast-cell-activation` is Level 1 with zero controlled tryptase studies. The Vienna mast-cell–OI link (`pmid:41300853`, 70.3% vs 49.7%) is uncontrolled, tested mediators in 12/285 patients, and included hypotension/tachycardia/fainting in its mast-cell criteria (POTS p=0.054).
- **Citation hygiene:** All PMIDs are verified with no treatment advice; `pmid:11570618` has an unverified case definition and `pmid:32140630` is Fukuda (70% ICC), unreplicated.

### Handwaving / physiological plausibility check
- **Pro-tryptase vs. active tetramers:** Elevated BST reflects constitutive *inactive* pro-α-tryptase, whereas active `2α:2β` heterotetramers (`PMID:31337736`, ex vivo) require tissue degranulation; resting BST does not measure circulating PAR2 activity.
- **Endothelial sign flip:** `endothelial-dysfunction` shows *impaired* vasodilation (`pmid:32154656`, `pmid:33829023`) and high ET-1 (`pmid:35317812`, `pmid:36902264`, `pmid:38600563`), whereas Step 3 invokes PAR2/mast-cell *vasodilators* without a bridge.
- **Confounding:** *TPSAB1* CNV varies by ancestry (needing same-pipeline ancestry-matched ddPCR controls); BST is confounded by eGFR, age, and `KIT D816V`.

### Conflicts with card `contradicts` studies
- No connected card is `contested` or tests *TPSAB1*/BST. Card `contradicts` entries: `pmid:35821115` (`inherited-genetic-risk`, refuting TRA SNPs `pmid:26859813`), `pmid:16378795` (`orthostatic-intolerance-cerebral-blood-flow`, tilt instability 30% vs 48% in controls), and `pmid:29426834` (`endothelial-dysfunction`, null resting/18 h RHI); `mast-cell-activation` has none (`pmid:29223146` was null on enriched precursors).

### Status verdict & rationale
- **Verdict:** `early_idea`
- **Rationale:** The endothelial/PAR2 bridge is sign-strained, `pmid:41300853` is circular, and `PMID:34174297`/`PMID:41265079` cap plausibility; however, GWAS-blind *TPSAB1* ddPCR in archived ME/CFS DNA is a concrete, untested check.

### Distilled testable kernels & triage scores (3–9)
*Internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID.*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-010a` | *TPSAB1* ddPCR (+ `KIT D816V`) on archived DNA from n ≥ 1,000 CCC/IOM ME/CFS vs ancestry-matched same-pipeline controls, OI-stratified, plus eGFR-adjusted BST where serum exists. | 2 | 2 | 2 | **6** | **DecodeME** (saliva DNA); **UK ME/CFS Biobank**, **AusME**, **searchMECFS** |

- **Biggest falsifying caveat (`K-010a`):** HαT prevalence matching 4–7.5% controls (`PMID:34174297`) overall and in OI, or milder autonomic deficits in HαT+ (`PMID:41265079`), refutes *TPSAB1* CNV as an ME/CFS subgroup driver.
