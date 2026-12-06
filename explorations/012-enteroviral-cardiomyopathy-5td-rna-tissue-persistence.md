> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 012: Chronic Enteroviral Dilated Cardiomyopathy as a Multi-Marker Analogy: 5'-Terminally Deleted Enterovirus RNA and 2A-Protease Tissue Persistence

| Field | Value |
|---|---|
| **ID** | `012` |
| **Title** | Enteroviral cardiomyopathy analogy: 5'-terminally deleted EV RNA and 2A-protease persistence |
| **Lens** | Lens 4: Disease analogy |
| **Cards connected** | [`persistent-enterovirus-infection`](../cards/persistent-enterovirus-infection.yaml), [`infection-trigger`](../cards/infection-trigger.yaml), [`impaired-energy-production-after-exertion`](../cards/impaired-energy-production-after-exertion.yaml), [`immune-cell-gene-expression`](../cards/immune-cell-gene-expression.yaml) |
| **Target gap / untested link** | Neither 5'-terminally deleted (5'-TD) enterovirus RNA (`5'-RACE-PCR`), strand-specific (+)/(−) RNA ratios, nor viral 2A-protease cleavage footprints have been assayed in ME/CFS muscle or gastric biopsies, leaving the Level-0 enterovirus card unresolved. |
| **Created** | 2026-12-06 |
| **Status** | `discarded` |

## 1. Core idea (1 paragraph)

Chronic enteroviral dilated cardiomyopathy (DCMi)—persistent Group-B Coxsackievirus (EV-B) in myocardium—spans four ME Atlas cards: acute viral onset (`infection-trigger`, L2), enterovirus persistence (`persistent-enterovirus-infection`, L0), exertional metabolic impairment (`impaired-energy-production-after-exertion`, L3, contested; `pmid:14570830`), and lower IFN-α transcripts (`immune-cell-gene-expression`, L2, contested; `pmid:39435656`). In human DCMi biopsies, persistent EV-B exists as **5'-terminally deleted (5'-TD) RNA** (7–50 nt deleted in 5'-UTR domain I) with low load, low (+)/(−) strand ratio, **no culturable virions**, retained **2A protease**, and **IFN-β suppression** (`PMID:18378272`, `PMID:27434549`, `PMID:32686697`, `PMID:36475766`). Importing DCMi's **quantitative 5'-RACE-PCR** and **2A-protease cleavage assays** tests whether ME/CFS blood/culture/PCR nulls (`pmid:42941838`, `pmid:7893870`, `pmid:8863367`) missed tissue-restricted 5'-TD genomes—or closes that loophole.

## 2. Proposed mechanistic chain

`acute enterovirus infection -> 3Dpol 5'-UTR recombination -> tissue-restricted 5'-TD EV-B RNA (low (+)/(−) ratio, non-cytolytic) -> viral 2A protease cleavage of eIF4G/dystrophin + IFN-β suppression -> chronic myocyte bioenergetic vulnerability`

- **Step 1 (5'-TD evasion):** EV-B `3Dpol` generates **5'-TD** RNAs lacking 5'-UTR stem-loop I (`PMID:42497213`), persisting in striated muscle at low load (~8×10² copies/μg) and low (+)/(−) ratio (~4.8 in myocardium, `PMID:27434549`), yielding no lytic progeny (`pmid:42941838`, `pmid:7893870`) and remaining tissue-restricted (explaining whole-blood CATCH-EVseq 0/6, `pmid:42941838`).
- **Step 2 (IFN subversion):** Longer 5'-TD RNAs (~50 nt deleted) evade sensing and **suppress IFN-β/ISG15** (`PMID:32686697`, `PMID:42497213`), enabling non-necrotic persistence and echoing lower IFN-α transcripts (`pmid:39435656`).
- **Step 3 (2A-protease myopathy):** 5'-TD deletions preserve **2A protease activity** (`PMID:36475766`), cleaving host `eIF4G`/sarcolemmal proteins and plausibly impairing muscle lactate/pH recovery (`pmid:14570830`, `pmid:21749371`).

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence:** 5'-TD EV-B is a verified human mechanism for non-lytic viral RNA persistence in striated muscle after acute infection (`PMID:18378272`, `PMID:27434549`).
- **PEM scope:** All four cards carry `explains_pem: false`. Baseline 5'-TD RNA and 2A cleavage establish **chronic myocyte vulnerability**, not a 12–48 h delayed PEM cascade.

## 4. Falsifiable prediction and concrete study design

- **Primary prediction:** Post-infectious CCC/ICC patients with abnormal exercise lactate (`pmid:14570830`) or chronic GI symptoms (`pmid:17872383`) harbour **5'-TD EV-B RNA** (domain-I deletions, +/− ratio <10) and 2A cleavage products in muscle/gastric biopsies more often than controls, despite negative paired blood.
- **Design:** Blinded biopsy study (n ≥ 40 post-infectious CCC/ICC, 40 matched sedentary controls; vastus lateralis or indicated gastric biopsy): **(i)** **quantitative 5'-RACE-PCR + sequencing** (`PMID:32686697`, `PMID:27434549`), **(ii)** strand-specific (+)/(−) RT-ddPCR, **(iii)** paired blood EV capture, **(iv)** cleaved `eIF4G`/dystrophin immunoblot and `IFN-β`/`ISG15`.
- **Supports:** 5'-TD EV-B RNA (low +/− ratio and/or 2A cleavage) enriched in ME/CFS tissue with negative paired blood.
- **Refutes:** Zero/equal 5'-TD RNA in blinded CCC/ICC biopsies vs controls (`pmid:8148439`, `pmid:8777836`, `pmid:8863367`).

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** **UK ME/CFS Biobank**, **AusME Registry and Biobank**, and **searchMECFS** hold blood/PBMC biospecimens only; none lists muscle or gastric biopsies, so a **new biopsy protocol** is required.
- **Trials (`registry/trials.yaml`):** None identified.

## 6. Literature reality check (verified fetched records)

### 6a. ME/CFS overlap check
PubMed (2026-12-06): `(chronic fatigue syndrome[tiab] OR myalgic encephalomyelitis[tiab])` + `("5'-terminally deleted"[tiab] OR "5'-terminal deletion"[tiab] OR "terminal deletion"[tiab] OR "5'-RACE"[tiab]) AND enterovirus[tiab]` → 0 hits; + `enterovirus[tiab] AND ("2A protease"[tiab] OR "2Apro"[tiab] OR dystrophin[tiab])` → 0 hits.

### 6b. Non-ME/CFS bridge support
- **Human myocarditis/DCMi cardiac biopsy studies (non-ME/CFS):** `PMID:18378272` — *5' terminal deletions in the genome of a coxsackievirus B2 strain occurred naturally in human heart* (2008); `PMID:27434549` — *Major Persistent 5' Terminally Deleted Coxsackievirus B3 Populations in Human Endomyocardial Tissues* (2016) (8×10² copies/μg, +/− ratio 4.8); `PMID:32686697` — *Major 5'terminally deleted enterovirus populations modulate type I IFN response in acute myocarditis patients and in human cultured cardiomyocytes* (2020) (human patients + cultured cardiomyocytes).
- **Preclinical / in vitro mechanistic support (non-ME/CFS; mice and cultured human cardiomyocytes):** `PMID:36475766` — *Enterovirus-Cardiomyocyte Interactions: Impact of Terminally Deleted Genomic RNAs on Viral and Host Functions* (2023) (in vitro cardiomyocyte/reporter assays showing retained 2A protease activity); `PMID:42497213` — *EV-B 3D polymerase remodels viral populations through 5'UTR recombination to subvert cardiac antiviral innate immunity* (2026) (primary human cardiomyocytes + immunocompetent mice).

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- That cardiomyocyte 5'-TD EV-B persistence generalizes to adult skeletal myofibres or gastric mucosa.
- That older null muscle RT-PCR studies used 5'-UTR primers overlapping deleted domain-I regions or missed low-copy dsRNA.
- That exertional myocyte stress transiently boosts 2A-protease translation or mitochondrial dysfunction in 5'-TD-positive muscle.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **Flawed PCR-evasion premise:** Standard EV RT-PCR targets internal 5'-UTR domains (II–V), not the deleted 7–50 nt terminus; 5'-TD RNA does not explain muscle nulls (`pmid:8863367` 0/29, `pmid:8777836` 0/34) or Glasgow's non-replication (`pmid:8148439`), leaving only a marginal 1990s sensitivity gap.
- **Unverified anchors:** Both subgroup hooks (`pmid:14570830` lactate; `pmid:17872383` gastric VP1/RNA) are `case_definition: unverified` (`context`, Level-0 card); `pmid:21749371` is an unreplicated Fukuda `early_signal`.
- **Artefact & biopsy barrier:** Low-copy 5'-RACE-PCR (~8×10² copies/μg, `PMID:27434549`) risks RT-truncation false positives without synthetic full-length controls; no `registry/` resource holds muscle/gastric biopsies, forcing invasive sampling.

### Handwaving / physiological plausibility check
- **Tissue tropism:** All 5'-TD data (`PMID:18378272`, `PMID:27434549`, `PMID:32686697`, preclinical `PMID:36475766`/`PMID:42497213`) derive from CAR-rich, post-mitotic cardiomyocytes—not low-CAR adult skeletal myofibres or rapidly renewing gastric mucosa.
- **Stoichiometry & compartment leaps:** Linking low-copy 2A-protease dystrophin/eIF4G cleavage to exertional lactate/pH recovery without overt myopathy, and equating cardiac IFN-β suppression (`PMID:32686697`) with PBMC IFN-α reduction (`pmid:39435656`, n=14) despite blood-negative PCR (`pmid:42941838`), is handwaving.

### Conflicts with card `contradicts` studies
- `persistent-enterovirus-infection` (L0, `contested: null`): no `contradicts` entries, but both verified studies are null (`pmid:8863367`, `pmid:42941838`), plus `pmid:8148439`, `pmid:8777836`, `pmid:7893870`, `pmid:1433120`.
- `infection-trigger` (L2, `contested: null`): no `contradicts` entries; null context studies include `pmid:39046739`, `pmid:7752755`.
- `impaired-energy-production-after-exertion` (L3, **contested rung 3**): `pmid:42212259` (`contradicts`, n=53/19) found no Day-2 CPET drop; `pmid:8618560` found no Day-2 PCr fall.
- `immune-cell-gene-expression` (L2, **contested rung 2**): `pmid:28172519` (CCC, n=25/25) and `pmid:21479222` (Fukuda, n=64/64) both `contradicts` with zero differential expression, undercutting `pmid:39435656`.

### Status verdict & rationale
- **Verdict:** `discarded`
- **Rationale:** Rests on a Level-0 card with null verified studies, two contested cards, a weak 5'-UTR evasion excuse, implausible tissue/compartment leaps, and invasive biopsies. No treatment advice.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-012a` | Blinded CCC/ICC vastus lateralis biopsy vs controls: strand-specific (+)/(−) EV RT-ddPCR, synthetic-controlled 5'-RACE-PCR, and paired blood capture. | 2 | 1 | 1 | **4** | New biopsy study required (none in `registry/`) |

- **Biggest falsifying caveat (`K-012a`):** Zero or control-equal EV RNA/5'-TD signals by artefact-controlled RT-ddPCR/5'-RACE-PCR in blinded CCC/ICC muscle biopsies closes the persistent enterovirus loophole.
