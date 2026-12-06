> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 011: Primary Sjögren's Disease as a Multi-Marker Analogy: Extrafollicular DN2 B Cells and Non-Length-Dependent Small-Fibre Neuropathy

| Field | Value |
|---|---|
| **ID** | `011` |
| **Title** | Primary Sjögren's disease analogy: extrafollicular DN2 B cells and non-length-dependent SFN |
| **Lens** | Lens 4: Disease analogy |
| **Cards connected** | [`autoimmunity-autoantibodies-b-cells`](../cards/autoimmunity-autoantibodies-b-cells.yaml), [`small-fibre-neuropathy`](../cards/small-fibre-neuropathy.yaml), [`immune-cell-gene-expression`](../cards/immune-cell-gene-expression.yaml), [`autonomic-imbalance`](../cards/autonomic-imbalance.yaml) |
| **Target gap / untested link** | Extrafollicular DN2 B cells (`IgD− CD27− CXCR5− CD11c+`) and thigh/calf IENFD ratios (<1.0, non-length-dependent ganglionopathy) are untested in ME/CFS despite rituximab failure (`pmid:30934066`), plasma-cell early signals (`pmid:40703261`), and biopsy SFN (`pmid:41576003`). |
| **Created** | 2026-12-06 |
| **Status** | `early_idea` |

## 1. Core idea (1 paragraph)

Primary Sjögren's disease (pSS) spans four ME Atlas cards: rituximab-refractory B-cell hyperactivity (`autoimmunity-autoantibodies-b-cells`, L2, contested; rituximab failed in ME/CFS `pmid:30934066` and pSS `PMID:31804258`), small-fibre neuropathy (`small-fibre-neuropathy`, L1; 52.6% in `pmid:41576003`), altered immune transcriptomes (`immune-cell-gene-expression`, L2, contested; `pmid:39394558`, `pmid:28494812`), and cardiovagal loss (`autonomic-imbalance`, L3, contested). Two pSS assays remain untested in ME/CFS: **(i)** flow cytometry for **extrafollicular DN2 B cells (`CD19+ IgD− CD27− CXCR5− CD11c+ T-bet+`)** (`PMID:42463856`) feeding CD20-low plasma cells, and **(ii)** **thigh/calf IENFD ratios** detecting **non-length-dependent (NLD) ganglionopathy** (80% of pSS-SFN, `PMID:32012291`).

## 2. Proposed mechanistic chain

`TLR7/IFN/IL-21 + BAFF priming -> extrafollicular aNAV -> DN2 B-cell expansion (CD19+ IgD− CD27− CXCR5− CD11c+ T-bet+) -> CD20-low plasmablast/plasma-cell autoantibodies -> dorsal-root/autonomic ganglionopathy (thigh/calf IENFD < 1.0) & cardiovagal loss`

- **Step 1 (extrafollicular skewing):** ME/CFS B-cell studies gated classical subsets (`pmid:23480187`, `pmid:26646713`), while separate cohorts found raised baseline BAFF (`PMID:27536947`) and IL-21/activin A without CXCL13 rise (`PMID:35482424`). In pSS, this extrafollicular axis expands age-independent `CXCR5− CD11c+` **aNAV/DN2 B cells** (`PMID:42463856`), feeding CD38+ plasma cells that survive CD20 depletion (`pmid:30934066`) yet respond in uncontrolled anti-CD38 pilots (`pmid:40703261`).
- **Step 2 (NLD ganglionopathy):** Ganglionic immune injury causes patchy **NLD SFN** (thigh IENFD reduced ≥ calf), seen in 80% of pSS-SFN (`PMID:32012291`).
- **Step 3 (autonomic readout):** Ganglionic loss lowers baroreflex/HF-HRV (`pmid:38251045`, `pmid:31906988`) while sparing sudomotor conductance in sensory-predominant cases (`pmid:42082542`).

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence:** BAFF-supported DN2 maturation and long-lived CD38+ plasma cells sustain autoantibodies after acute triggers clear (`PMID:42463856`).
- **PEM scope:** All four cards carry `explains_pem: false`. DN2 frequencies and structural IENFD loss target **baseline immune-neuropathic stratification** and the negative rituximab vs uncontrolled anti-CD38/immunoadsorption discrepancy, not a 12–48 h exertional crash.

## 4. Falsifiable prediction and concrete study design

- **Primary prediction:** SSA/SSB-negative CCC/ICC ME/CFS patients (especially post-infectious SFN+) show higher circulating `CD19+ IgD− CD27− CXCR5− CD11c+` DN2/aNAV B cells than controls, and paired thigh/calf biopsies show NLD IENFD ratios (<1.0) tracking DN2%.
- **Design:** **(i)** Flow cytometry (`CD19, IgD, CD27, CXCR5, CD11c, CD21, CD38, T-bet`) on cryopreserved PBMCs (n ≥ 60 SSA/SSB-negative CCC/ICC, 40 matched controls, 25 pSS controls); **(ii)** individual thigh/calf IENFD ratios (including re-analysis of `pmid:41576003`) vs DN2% and HF-HRV.
- **Supports:** Age-adjusted DN2% is raised vs controls and tracks NLD ratio (<1.0) or BAFF/IL-21.
- **Refutes:** DN2/aNAV match controls (`pmid:26646713`, `pmid:40141440`), **or** SFN is strictly length-dependent without B-cell association.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** **UK ME/CFS Biobank**, **AusME Registry and Biobank**, and **searchMECFS** hold cryopreserved PBMCs/serum for DN2 flow cytometry and BAFF/IL-21.
- **Trials (`registry/trials.yaml`):** `NCT07529197` (observational immunoadsorption, `RECRUITING`) fits baseline sampling; `NCT07724834` (`NOT_YET_RECRUITING`) and `NCT06952413` (`RECRUITING`) are interventional biomarker hosts only, not treatment advice.

## 6. Literature reality check (verified fetched records)

### 6a. ME/CFS overlap check
PubMed (2026-12-06): `(chronic fatigue syndrome[tiab] OR myalgic encephalomyelitis[tiab])` + `("DN2"[tiab] OR "double-negative B"[tiab] OR "double negative B"[tiab] OR "CD11c+ B"[tiab] OR "age-associated B"[tiab])` → 0 hits; + `"non-length-dependent"[tiab] AND ("small fiber"[tiab] OR "small-fiber"[tiab] OR neuropathy[tiab])` → 1 hit (`pmid:37968647`, on card; CHEPs/Sudoscan, no biopsies). Related (no DN2 gating):
- `PMID:35482424` — *EBV/HHV-6A dUTPases contribute to myalgic encephalomyelitis/chronic fatigue syndrome pathophysiology by enhancing TFH cell differentiation and extrafollicular activities* (2022) (raised activin A/IL-21, null CXCL13).
- `PMID:27536947` — *Serum BAFF and APRIL Levels, T-Lymphocyte Subsets, and Immunoglobulins after B-Cell Depletion Using the Monoclonal Anti-CD20 Antibody Rituximab in Myalgic Encephalopathy/Chronic Fatigue Syndrome* (2016) (raised baseline BAFF).

### 6b. Non-ME/CFS bridge support
- **Human pSS DN2 B cells (non-ME/CFS):** `PMID:42463856` — *Extrafollicular B cell peripheral subpopulations in Sjögren's disease: expansion of DN2 and aNAV B cells* (2026) (40 SjD vs 34 controls; P = 0.006).
- **Human pSS rituximab trials (non-ME/CFS):** `PMID:31804258` — *Can We Expect Any Effect of Rituximab on Fatigue in Primary Sjögren Syndrome?: A Systematic Review and Critical Appraisal* (2021).
- **Human pSS NLD-SFN (non-ME/CFS):** `PMID:32012291` — *Small fiber neuropathy in Sjögren syndrome: Comparison with other small fiber neuropathies* (2020) (80% NLD).

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- That ME/CFS DN2 B cells generate conformational anti-GPCR/anti-ganglionic autoantibodies missed by linear yeast-display/bead panels.
- That individual thigh/calf IENFD ratios in existing ME/CFS biopsy cohorts will show NLD ganglionopathy obscured by group means.
- That cryopreserved PBMCs preserve `CXCR5`/`CD11c` staining intensity relative to fresh blood.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **CD20+ DN2 kinetics:** DN2 B cells (`IgD− CD27− CXCR5− CD11c+`) express CD20 and are depleted by 12-month rituximab (`pmid:30934066`, n=151 CCC, 26.0% vs 35.1% placebo). An uncontrolled n=10 anti-CD38 pilot (`pmid:40703261`) cannot rescue DN2 cells; if CD20− plasma cells drive illness, DN2 expansion is non-essential.
- **Distal-predominant biopsies:** In `pmid:41576003` (170 ICC/IOM vs 73 historical controls), calf IENFD fell 13.4% (8.79 vs 10.15) vs thigh 4.9% (12.78 vs 13.44)—length-dependent (1.45 vs 1.32), opposite to pSS NLD ganglionopathy.
- **Criteria drift:** `pmid:28494812` uses broad 3-month adolescent fatigue (`other`), `pmid:39394558` is n=4 vs 4, and `pmid:42082542`/`pmid:31906988` use Fukuda. No treatment advice.

### Handwaving / physiological plausibility check
- Unidentified "conformational" ganglionic autoantibodies clash with null CSF antibodies (`pmid:34589868`), null denervation–exercise correlation (`pmid:33577778`), `CD21+` memory shifts (`pmid:26646713`, opposite `CD21−` DN2), and fewer plasmablasts (`pmid:23480187`). Sensory DRG loss does not imply cardiovagal loss; age, adiposity, infection, and freeze–thaw (`CXCR5`/`CD11c`) confound gating.

### Conflicts with card `contradicts` studies
- `autoimmunity-autoantibodies-b-cells` (L2, contested): `pmid:30934066` (rituximab RCT); `pmid:40141440` (rung 2; 172 CCC, null REAP/Luminex).
- `immune-cell-gene-expression` (L2, contested): `pmid:28172519` (rung 2; 25 CCC, null DEGs/BCR); `pmid:21479222` (rung 2; 64 vs 64); `pmid:39435656` (lower IFN-α/Ig).
- `autonomic-imbalance` (L3, contested): `pmid:9505867` (rung 3; 38 vs 38), `pmid:9430800`, `pmid:34970156`, `pmid:29855991` (null HRV).
- `small-fibre-neuropathy` (L1): no `contradicts`; `pmid:42082542` null skin conductance.

### Status verdict & rationale
- **Verdict:** `early_idea`
- **Rationale:** The pSS loop collides with CD20+ DN2 biology, distal-predominant biopsies, and multi-card nulls, but two narrow assays remain untested and cheaply falsifiable.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-011a` | Gate DN2/aNAV B cells (`IgD− CD27− CXCR5− CD11c+ CD21−`) in SSA/SSB-negative CCC/ICC vs matched (+ pSS) controls, BAFF/IL-21-stratified. | 2 | 2 | 2 | **6** | **UK ME/CFS Biobank**, **AusME**, **searchMECFS** (after QC); `NCT07529197` |
| `K-011b` | Re-analyse individual thigh/calf IENFD ratios (<1.0 vs ≥1.0) with pairwise tests in `pmid:41576003`. | 2 | 1 | 3 | **6** | Existing data (`pmid:41576003`) |

- **Biggest falsifying caveat (`K-011a`):** Equal adjusted DN2/aNAV frequencies in SSA/SSB-negative CCC/ICC patients and controls (even high-BAFF) closes the extrafollicular arm.
- **Biggest falsifying caveat (`K-011b`):** No excess of individual thigh/calf ratios <1.0 confirms length-dependent SFN, refuting ganglionopathy.
