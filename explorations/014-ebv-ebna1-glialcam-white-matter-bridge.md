> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 014: EBV `EBNA1`–`GlialCAM` (`HEPACAM`) Mimicry Bridging Herpesvirus Reactivation to White-Matter Glial Dysfunction

> **Length limit:** at most 1,500 words in total for the whole file, Section 8 included (check with `wc -w`). Leads `001`–`006` predate this limit and are not rewritten.

| Field | Value |
|---|---|
| **ID** | `014` |
| **Title** | EBV `EBNA1`–`GlialCAM` (`HEPACAM`) Mimicry Bridging Herpesvirus Reactivation to White-Matter Glial Dysfunction |
| **Lens** | Lens 2: Swanson bridge |
| **Cards connected** | [`herpesvirus-reactivation`](../cards/herpesvirus-reactivation.yaml), [`neuroinflammation`](../cards/neuroinflammation.yaml) |
| **Target gap / untested link** | No causal-map edge links `herpesvirus-reactivation` to `neuroinflammation` (both Level 2, uncontested). |
| **Created** | 2026-12-06 |
| **Status** | `early_idea` |

## 1. Core idea (1 paragraph)

The `neuroinflammation` card rests on diffusion MRI white-matter cytotoxic-like edema and microglial shape change/depletion (`pmid:41834684`, `pmid:42227214`) plus lower anterior cingulate myo-inositol (`pmid:34609538`), while TSPO-PET failed to replicate (`pmid:34815320`). Importing a mechanism from multiple sclerosis (MS) and leukodystrophy channelopathy, we propose that intermittent/abortive EBV reactivation (`pmid:32129496`, `pmid:40143349`, `pmid:28303641`) sustains **EBNA1** IgG cross-reacting with phosphorylated **`GlialCAM` (`HEPACAM`)** (`PMID:35073561`, `PMID:40063790`). Because GlialCAM chaperones **ClC-2** and **MLC1** at astrocytic endfeet to regulate white-matter water homeostasis (`PMID:21419380`, `PMID:38487253`), anti-GlialCAM cross-reactivity could drive non-macrophagic white-matter edema in an EBV-linked subgroup.

## 2. Proposed mechanistic chain

- **Step 1 (`herpesvirus-reactivation -> anti-EBNA1/GlialCAM IgG`):** Intermittent/abortive EBV exposure—plasma/sputum EBV DNA (`pmid:32129496`, `pmid:40143349`), anti-dUTPase IgG (`pmid:28303641`, `pmid:41451845`), EBNA-6 reactivity (`pmid:28604802`)—matures **EBNA1** B cells into IgG cross-reacting with modified **GlialCAM** (plus **ANO2**, **CRYAB**) (`PMID:35073561`, `PMID:40063790`).
- **Step 2 (`anti-GlialCAM IgG -> GlialCAM–MLC1–ClC-2`):** Gliovascular IgG perturbs **GlialCAM–MLC1–ClC-2** localization and chloride-coupled astrocyte volume regulation (`PMID:21419380`, `PMID:38487253`).
- **Step 3 (`GlialCAM–ClC-2 -> white-matter glial dysfunction`):** Impaired astrocytic water buffering produces white-matter cytotoxic-like edema (`pmid:41834684`, `pmid:42227214`) and lower myo-inositol (`pmid:34609538`) without TSPO-PET macrophage activation (`pmid:34815320`).

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence after trigger:** Memory B/plasma cells sustain cross-reactive IgG even when plasma or throat-wash EBV DNA is absent (`pmid:28604802`, `pmid:37526404`). Because Level 2 rests on HHV-6/HHV-7 (`pmid:36653846`), this targets post-EBV or anti-dUTPase+ subgroups.
- **PEM and timescale plausibility:** Both cards have `explains_pem: false`. This is strictly a **resting/baseline mechanism**, not a 12–48 h PEM cascade.

## 4. Falsifiable prediction and concrete study design

- **Primary falsifiable prediction:** CCC/ICC ME/CFS patients (especially post-EBV-onset / anti-dUTPase+ strata) show higher EBNA1-blockable serum IgG against **phosphorylated GlialCAM** (`PMID:40063790`) than EBV-seropositive controls, below or overlapping MS controls.
- **Concrete study / assay design:** Peptide ELISA (EBNA1, phospho-GlialCAM, ANO2, CRYAB + soluble-EBNA1 blocking) on banked sera: n ≥ 150 CCC/ICC ME/CFS, n ≥ 100 EBV+ controls, n ≥ 50 MS positive controls, adjusted for age, sex, and total EBV IgG. Secondary gate: correlate with white-matter diffusion MRI hindered water ratio.
- **Supports:** Raised EBNA1-blockable anti-GlialCAM IgG in ME/CFS vs EBV+ controls, tracking diffusion MRI shifts.
- **Refutes:** Equal anti-GlialCAM/ANO2/CRYAB IgG in ME/CFS and EBV+ controls while MS controls in the same assay show clear elevation.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** **UK ME/CFS Biobank** stores >600 donors (**ME/CFS, MS positive controls, healthy controls**); **AusME Registry and Biobank** and **searchMECFS** offer replication sera.
- **Trials (`registry/trials.yaml`):** Observational `NCT05127980` (`RECRUITING`) and `NCT07256795` (`ENROLLING_BY_INVITATION`) match both arms; interventional `NCT03759522`/`NCT07597902` (`RECRUITING`) are context only (no treatment advice).

## 6. Literature reality check (verified fetched records)

> Only include PMIDs/DOIs verified inside `cards/` or fetched from PubMed / Europe PMC during this session, with exact title and year.

### 6a. ME/CFS overlap check (has `A + B` or this loop already been studied in ME/CFS?)
- PubMed search `("myalgic encephalomyelitis"[Title/Abstract] OR "chronic fatigue syndrome"[Title/Abstract]) AND ("GlialCAM" OR "HEPACAM" OR "ANO2" OR "anoctamin-2")` (2026-12-06): **0 records**.
- `PMID:42125999` — *Molecular Mimicry Between Epstein-Barr Virus and Human Herpesvirus-6 Proteins and Central Nervous System Proteins: Implications for T and B Cell Immunogenicity in an In Silico Study.* (2026). Computational screen only.

### 6b. Non-ME/CFS bridge support (do component links exist in human/medical literature?)
- `A -> X`: `PMID:35073561` — *Clonally expanded B cells in multiple sclerosis bind EBV EBNA1 and GlialCAM.* (2022). Human MS repertoire/structure/serology (non-ME/CFS) + mouse EAE.
- `A -> X`: `PMID:40063790` — *Antibody reactivity against EBNA1 and GlialCAM differentiates multiple sclerosis patients from healthy controls.* (2025). Human cohort (650 MS vs 661 controls, non-ME/CFS).
- `X -> B`: `PMID:21419380` — *Mutant GlialCAM causes megalencephalic leukoencephalopathy with subcortical cysts, benign familial macrocephaly, and macrocephaly with retardation and autism.* (2011). Human genetics (40 MLC patients, non-ME/CFS).
- `X -> B`: `PMID:38487253` — *Megalencephalic leukoencephalopathy with subcortical cysts: a variant update and review of the literature.* (2024). Human review of GlialCAM–ClC-2 white-matter edema.

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- Whether serum anti-GlialCAM IgG crosses the blood–brain barrier to perturb ClC-2/MLC1 without demyelination, whether intracellular phospho-epitopes are accessible *in vivo*, and whether ME/CFS HLA alleles aid epitope spreading are speculative.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **MS specificity & EBNA1 gap:** `PMID:35073561` isolated anti-EBNA1/GlialCAM reactivity from clonally expanded MS CSF B cells (mouse EAE pathogenicity), not ME/CFS blood. A CCC EBV array (`pmid:28604802`, n=92/50) found similar EBV IgG except **EBNA-6**—not EBNA1; `pmid:32129496` found no antibody excess.
- **Not the Level-2 driver:** `herpesvirus-reactivation` Level 2 rests on HHV-6/HHV-7 (`pmid:36653846`, Fukuda); EBV DNA was null in larger/CCC cohorts (`pmid:37526404` p=0.54; `pmid:28604802`; `pmid:34422848`).
- **Confounding:** >90% adult EBV seroprevalence, total EBNA1 IgG, and `HLA-DRB1*15:01` confound mimicry titers.

### Handwaving / physiological plausibility check
- **BBB & topology:** *Serum* IgG faces a ~200–500× CSF gradient across an intact BBB (no vasogenic edema, `pmid:42227214`; no oligoclonal bands). `PMID:35073561`'s phospho-GlialCAM epitope is **intracellular**, inaccessible to circulating IgG in intact astrocytes.
- **MRI/MRS mismatch:** *HEPACAM*/ClC-2 loss (`PMID:21419380`, `PMID:38487253`) causes macrocephaly and vacuolating white matter with raised diffusivity—opposite to unreplicated `pmid:41834684`/`pmid:42227214` (minimal DTI, lower hindered water). Lower myo-inositol (`pmid:34609538`) and higher choline (`pmid:30617782`) are gray-matter ACC Fukuda findings.

### Conflicts with card `contradicts` studies
- `neuroinflammation` (`contested: null`) has one `role: contradicts` study (`pmid:34815320`, null TSPO-PET, n=9/9 Fukuda), sidestepped via non-macrophagic edema. `herpesvirus-reactivation` (`contested: null`) has no `contradicts` studies, but `context` nulls (`pmid:37526404`, `pmid:28604802`, `pmid:34422848`; unverified `pmid:2849717`) undercut EBV.

### Status verdict & rationale
- **Verdict:** `early_idea`
- **Rationale:** The GlialCAM–ClC-2 white-matter edema bridge is physiologically broken (intracellular epitope, BBB, MLC-vs-DTI mismatch), but EBV–CNS mimicry serology is untested in ME/CFS and cheaply falsifiable using **UK ME/CFS Biobank** MS controls.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-014a` | EBNA1-blockable serum IgG ELISA (phospho-GlialCAM, ANO2, CRYAB) in banked CCC/ICC ME/CFS (post-EBV/anti-dUTPase+) vs EBV+ and MS controls, adjusted for EBNA1 IgG and `HLA-DRB1*15:01`. | 2 | 2 | 2 | **6** | **UK ME/CFS Biobank** (ME/CFS + MS + HC); **AusME**, **searchMECFS** |

- **Biggest falsifying caveat (`K-014a`):** Equal anti-phospho-GlialCAM/ANO2/CRYAB IgG in ME/CFS (including post-EBV/anti-dUTPase+ strata) and EBV+ controls while same-plate MS controls elevate refutes EBV–CNS mimicry.
