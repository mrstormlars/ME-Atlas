> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 015: Post-Infectious Hepcidin–Ferroportin Iron Maldistribution Bridging Acute Infection to Chronic Oxidative Stress

> **Length limit:** at most 1,500 words in total for the whole file, Section 8 included (check with `wc -w`). Leads `001`–`006` predate this limit and are not rewritten.

| Field | Value |
|---|---|
| **ID** | `015` |
| **Title** | Post-Infectious Hepcidin–Ferroportin Iron Maldistribution Bridging Acute Infection to Chronic Oxidative Stress |
| **Lens** | Lens 2: Swanson bridge |
| **Cards connected** | [`infection-trigger`](../cards/infection-trigger.yaml), [`oxidative-nitrosative-stress`](../cards/oxidative-nitrosative-stress.yaml) |
| **Target gap / untested link** | No causal-map edge links `infection-trigger` to `oxidative-nitrosative-stress` (both Level 2, uncontested). |
| **Created** | 2026-12-06 |
| **Status** | `discarded` |

## 1. Core idea (1 paragraph)

Acute infection raises ME/CFS incidence (`pmid:39804551`, `pmid:16950834`), and ME/CFS shows raised resting F2-isoprostanes (`pmid:16085177`), peroxides (`pmid:21455120`), MDA (`pmid:43027675`), and sex-dimorphic lymphocyte ROS (`pmid:40627396`), yet no map edge links these Level 2 cards. From post-COVID hematology (`PMID:38429458`), acute infection can trigger persistent **hepcidin (`HAMP`)–ferroportin (`SLC40A1`) iron maldistribution**—low serum iron with **monocyte iron loading**—yielding circulating **non-transferrin-bound iron (NTBI)** despite low iron (`PMID:26104728`) and an expanded **leukocyte labile iron pool (LIP)** (`PMID:11941513`, `PMID:22484774`) that catalyze Fenton lipid peroxidation and lymphocyte ROS.

## 2. Proposed mechanistic chain

- **Step 1 (`infection-trigger -> iron maldistribution`):** Acute infection induces IL-6-driven **hepcidin (`HAMP`)**, degrading macrophage **ferroportin (`SLC40A1`)**; in a post-acute subset, low serum iron, **monocyte iron loading**, and stress erythropoiesis persist (`PMID:38429458`).
- **Step 2 (`iron maldistribution -> NTBI & leukocyte LIP`):** Unbuffered iron yields plasma **NTBI** despite lower total iron (`PMID:26104728`) and enlarges monocyte/lymphocyte **LIP** (`PMID:11941513`, `PMID:22484774`).
- **Step 3 (`NTBI / LIP -> Fenton peroxidation & ROS`):** Catalytic `Fe2+` drives Fenton **F2-isoprostanes**, **peroxides**, and **MDA** (`PMID:26104728`, `PMID:39273059`) and **lymphocyte ROS** (`PMID:11941513`), matching `pmid:16085177`, `pmid:21455120`, `pmid:40627396`, `pmid:43027675`.

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence after trigger:** Post-COVID iron maldistribution and monocyte iron loading persist up to 1 year regardless of severity (`PMID:38429458`), sustaining tonic redox stress without ongoing viral replication.
- **PEM and timescale plausibility:** Both cards have `explains_pem: false`. This is strictly a **resting oxidative-tone mechanism**, not a 12–48 h PEM cascade.

## 4. Falsifiable prediction and concrete study design

- **Primary falsifiable prediction:** Post-infectious CCC/ICC ME/CFS shows higher **hepcidin-to-ferritin ratios**, raised **NTBI**, and expanded **leukocyte LIP** vs matched controls, positively tracking **F2-isoprostanes** and **MDA**.
- **Concrete study / assay design:** Sex-stratified case–control (n ≥ 80 post-infectious CCC/ICC vs n ≥ 80 controls, excluding anaemia, haemochromatosis, iron supplements): fasting hepcidin, ferritin, iron, transferrin saturation, sTfR, HPLC NTBI (`PMID:26104728`), flow-cytometric LIP (`PMID:22484774`), and F2-isoprostanes/MDA, adjusted for hs-CRP, IL-6, haemoglobin, and menstruation. First gate: banked plasma hepcidin, iron/ferritin/sTfR, NTBI, and F2-isoprostanes/MDA.
- **Supports:** Adjusted iron-maldistribution signature and higher NTBI/LIP tracking F2-isoprostanes/MDA.
- **Refutes:** Normal hepcidin, iron/ferritin/sTfR, NTBI, and LIP, or null correlation with F2-isoprostanes/MDA (`pmid:21119582`).

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** **UK ME/CFS Biobank**, **AusME Registry and Biobank**, and **searchMECFS** hold fasting sera and PBMCs for hepcidin/NTBI/F2-isoprostane screening.
- **Trials (`registry/trials.yaml`):** Observational `NCT07529197` (`RECRUITING`) collects post-infectious ME/CFS blood; interventional `NCT04542161` (`ACTIVE_NOT_RECRUITING`) and `NCT05373043` (`RECRUITING`) are baseline contexts only (no treatment advice).

## 6. Literature reality check (verified fetched records)

> Only include PMIDs/DOIs verified inside `cards/` or fetched from PubMed / Europe PMC during this session, with exact title and year.

### 6a. ME/CFS overlap check (has `A + B` or this loop already been studied in ME/CFS?)
- PubMed search for ME/CFS + hepcidin/ferroportin/NTBI/labile plasma iron (2026-12-06): 1 record (`PMID:38015302` — *Dysregulation of the Kynurenine Pathway, Cytokine Expression Pattern, and Proteomics Profile Link to Symptomology in Myalgic Encephalomyelitis/Chronic Fatigue Syndrome (ME/CFS).* (2024)); no hepcidin/NTBI/LIP peroxidation test.
- `PMID:12685490` — *Primary haemochromatosis: a missed cause of chronic fatigue syndrome?* (2002). Screened *HFE* haemochromatosis only.

### 6b. Non-ME/CFS bridge support (do component links exist in human/medical literature?)
- `A -> X`: `PMID:38429458` — *Iron dysregulation and inflammatory stress erythropoiesis associates with long-term outcome of COVID-19.* (2024). Human cohort (n=214, non-ME/CFS).
- `X -> B`: `PMID:26104728` — *Non-transferrin-bound iron is associated with biomarkers of oxidative stress, inflammation and endothelial dysfunction in type 2 diabetes.* (2015). Human study (non-ME/CFS): raised NTBI despite low iron, tracking MDA.
- `X -> B`: `PMID:11941513` — *The level of 8-oxo-7,8-dihydro-2'-deoxyguanosine is positively correlated with the size of the labile iron pool in human lymphocytes.* (2002) and `PMID:22484774` — *Leukocyte labile iron pool in patients with systolic heart failure.* (2012). Human leukocyte LIP studies (non-ME/CFS).
- `X -> B`: `PMID:39273059` — *Evaluation of Known Markers of Ferroptosis in Semen of Patients with Different Reproductive Pathologies and Fertile Men.* (2024). Human seminal plasma (non-ME/CFS): ferritin/transferrin tracking F2-isoprostanes.

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- Whether post-infectious iron maldistribution persists beyond 12 months in non-hospitalized or non-COVID ME/CFS, whether NTBI rises when hs-CRP is normal, and whether iron stores explain female-predominant lymphocyte ROS (versus lowering Fenton catalysis) are speculative.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **NTBI stoichiometry:** Hepcidin-driven ferroportin degradation lowers iron efflux and transferrin saturation (TSAT), *increasing* unsaturated transferrin capacity. Plasma NTBI arises at TSAT >70–85% or glycated transferrin in T2D (`PMID:26104728`), not non-diabetic hypoferremia.
- **Cell-type mismatch:** Ferroportin trapping loads monocytes/macrophages (`PMID:38429458`), not lymphocytes (which import holo-transferrin via TfR1); hypoferremia *shrinks* lymphocyte LIP, contradicting `pmid:40627396`.
- **Sex-dimorphism inversion:** Menstruation lowers premenopausal iron stores and hepcidin, opposing iron-catalyzed ROS in women (`pmid:40627396`, where men showed lipid damage).
- **Chronicity & citation stretch:** `PMID:38429458` lasted ≤1 yr post-COVID; chronic ME/CFS lacks sustained IL-6/CRP (`pmid:33367564` found *lower* pre-infection IL-6), and 36.4% of `pmid:37881452` are non-infectious. Seminal plasma (`PMID:39273059`) and T2D (`PMID:26104728`) are off-target.

### Handwaving / physiological plausibility check
Step 2 inverts iron chemistry and cell biology: generating plasma NTBI and lymphocyte ROS from macrophage iron trapping requires transferrin dysfunction or an unstated iron source. Only monocyte retention is coherent. No treatment advice appears.

### Conflicts with card `contradicts` studies
- `oxidative-nitrosative-stress` (uncontested) has one `contradicts` study: `pmid:21119582` (n=40 vs 40 Fukuda women) found null overall MDA (p=0.345), opposing `pmid:23185200` (n=24 vs 19). Also: `pmid:43027675` (null adjusted MDA vs long COVID), `pmid:40627396` (*higher* lymphocyte GSH), `pmid:21455120` (null ROC), and nulls `pmid:21552194`, `pmid:19906518`, `pmid:34444817`; most supports used CDC/Fukuda.
- `infection-trigger` (uncontested) has no `contradicts` study, but four `context` nulls (`pmid:39046739`, `pmid:7752755`, `pmid:34240822`, `pmid:42516718`).

### Status verdict & rationale
- **Verdict:** `discarded`
- **Rationale:** Step 2 inverts iron stoichiometry (hypoferremia opposes NTBI) and cell biology (lymphocytes lack ferroportin), collides with `pmid:40627396` sex dimorphism and `pmid:21119582` null MDA, and stretches T2D/seminal-plasma citations.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-015a` | Banked fasting CCC/ICC plasma (>1 yr post-infectious, sex/menstruation-stratified, CRP/IL-6-adjusted): test if raised hepcidin/ferritin ratio with low TSAT tracks resting F2-isoprostanes (dropping NTBI/lymphocyte claims). | 2 | 1 | 2 | **5** | **UK ME/CFS Biobank**, **AusME**, **searchMECFS**; `NCT07529197` |

- **Biggest falsifying caveat (`K-015a`):** Normal menstruation- and CRP-adjusted hepcidin/ferritin and TSAT—or null F2-isoprostane correlation—rules out persistent post-infectious iron maldistribution as a redox driver.
