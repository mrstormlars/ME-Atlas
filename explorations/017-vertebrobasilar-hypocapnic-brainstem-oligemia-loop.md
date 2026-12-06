> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 017: Loss of Vertebral-Artery Orthostatic Protection, Hypocapnic Brainstem Oligemia, and Medullary Autonomic Remodeling Loop

> **Length limit:** at most 1,500 words in total for the whole file, Section 8 included (check with `wc -w`). Leads `001`–`006` predate this limit and are not rewritten.

| Field | Value |
|---|---|
| **ID** | `017` |
| **Title** | Loss of Vertebral-Artery Orthostatic Protection, Hypocapnic Brainstem Oligemia, and Medullary Autonomic Remodeling Loop |
| **Lens** | Lens 1: Feedback loop |
| **Cards connected** | [`orthostatic-intolerance-cerebral-blood-flow`](../cards/orthostatic-intolerance-cerebral-blood-flow.yaml), [`brain-and-brainstem-mri-changes`](../cards/brain-and-brainstem-mri-changes.yaml) |
| **Target gap / untested link** | No ME/CFS study has separated vertebral-artery (VA) from internal-carotid (ICA) tilt CBF drops or paired VA flow with brainstem DTI. |
| **Created** | 2026-12-06 |
| **Status** | `discarded` |

## 1. Core idea (1 paragraph)

In healthy humans, tilt drops internal carotid artery (ICA) flow (~9%) while sparing vertebral artery (VA) flow via vasodilation; hypocapnia strips this protection, dropping VA flow an extra ~21%. We hypothesize that medullary–pontine remodeling lowers the orthostatic CO2 threshold and blunts VA conductance in ME/CFS, exposing pontomedullary perforators to daily hypocapnic oligemia—driving brainstem diffusion remodeling and worsening autonomic gain. The low-barrier test re-analyzes published Doppler data (`pmid:32140630`) for VA vs ICA flow/conductance and PetCO2, then pairs VA metrics with brainstem DTI.

## 2. Proposed mechanistic chain

- **Step 1 (`Brainstem -> Hypocapnia & lost VA protection`):** Medullary/pontine changes—NTS, RVLM, pontine tracts (`pmid:34355438`, `pmid:31671321`, `pmid:38347875`)—impair baroreflex buffering and lower the CO2 threshold, provoking orthostatic hypocapnia (`pmid:17263876`) and lost upright VA conductance rise (`PMID:22689443`).
- **Step 2 (`Poikilocapnic tilt -> Vertebrobasilar oligemia`):** Falling PaCO2 steepens VA decline beyond isocapnic hypotension (`PMID:25697830`), compounding the 24–26% CBF drop on sitting/tilt even with normal HR/BP (`pmid:32140630`, `pmid:33050553`).
- **Step 3 (`Daily oligemia -> DTI remodeling`):** Limited pontomedullary collateral reserve exposes the brainstem to sub-infarct water/myelin remodeling—analogous to MRI injury in severe orthostatic hypotension (`PMID:38723328`)—sustaining diffusivity shifts (`pmid:34355438`, `pmid:40624094`).

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence after trigger:** Daily upright posture re-triggers vertebrobasilar oligemia whenever PetCO2 or VA conductance falls.
- **PEM and timescale plausibility:** Both cards have `explains_pem: false`, and `pmid:33585505` found no total-%CBF correlation with 7-day post-tilt symptoms. This models **chronic postural maintenance**, not 12–48 h PEM.

## 4. Falsifiable prediction and concrete study design

- **Primary falsifiable prediction:** On tilt, CCC/ICC patients (especially hypocapnic) show larger % VA drop and blunted VA conductance rise vs controls, correlating with brainstem DTI.
- **Concrete study / assay design:** Stage 1: partition `pmid:32140630` (n=429 vs 44) by vessel (%ΔVA vs %ΔICA, conductance) and PetCO2, adjusting for VA hypoplasia (`PMID:24980216`). Stage 2: CCC/ICC (n ≥ 40) vs activity-matched controls in poikilocapnic vs isocapnic tilt + 3T/7T brainstem DTI.
- **Observation that supports the lead:** Lost VA conductance rise and disproportionate VA drop (attenuated by PetCO2 clamping), correlating with DTI independent of ICA drop and VA hypoplasia.
- **Observation that refutes the lead:** Preserved VA conductance rise (+10–15%) with proportional drops, or null VA–DTI correlation.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources (`registry/resources.yaml`):** No listed biobank (**UK ME/CFS Biobank**, **AusME Registry and Biobank**, **mapMECFS**) states paired VA/ICA Doppler + DTI; Stage 1 targets `pmid:32140630`.
- **Trials (`registry/trials.yaml`):** Observational `NCT07256795`, `NCT07963735`, `NCT06005246` could host Doppler + capnography add-ons (no treatment advice).

## 6. Literature reality check (verified fetched records)

> Only include PMIDs/DOIs verified inside `cards/` or fetched from PubMed / Europe PMC during this session, with exact title and year.

### 6a. ME/CFS overlap check (has `A + B` or this loop already been studied in ME/CFS?)
- PubMed search `("ME/CFS" OR "chronic fatigue syndrome" OR "myalgic encephalomyelitis") AND ("vertebral artery" OR "vertebrobasilar" OR "posterior circulation") AND ("tilt" OR "orthostatic" OR "standing")` (2026-12-06): **0 records**.
- `PMID:27114901` — *Autonomic correlations with MRI are abnormal in the brainstem vasomotor centre in Chronic Fatigue Syndrome.* (2016). Resting MRI vs 24-h BP/HR (n=25 vs 25); no tilt CBF/VA flow.

### 6b. Non-ME/CFS bridge support (do component links exist in human/medical literature?)
- `Tilt -> VA`: `PMID:22689443` — *Blood flow in internal carotid and vertebral arteries during orthostatic stress.* (2012). Healthy humans (n=6): tilt dropped ICA (−9.4%), sparing VA (+12.9%).
- `Hypocapnia -> VA`: `PMID:25697830` — *Impact of transient hypotension on regional cerebral blood flow in humans.* (2015). Healthy humans: hypocapnia dropped VA ~21% more than isocapnia.
- `Confounder`: `PMID:24980216` — *Anatomical vertebral artery hypoplasia and insufficiency impairs dynamic blood flow regulation.* (2015). Healthy women (n=28): VA insufficiency lowers CO2 reactivity.
- `Hypoperfusion -> MRI`: `PMID:38723328` — *Orthostatic hypotension, cognition and structural brain imaging in hemodynamically impaired patients.* (2024). Non-ME/CFS vascular cohort (n=337).

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- Whether non-infarct upright oligemia in ME/CFS causes DTI remodeling is unverified.
- Opposite diffusivity directions across Griffith vs Sunshine Coast cohorts may reflect stage or method differences.
- Whether medullary oligemia triggers hyperventilation within one tilt is untested.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **Broken Step 3:** A ~24–26% upright CBF drop (`pmid:32140630`) stays above ischemic thresholds and is buffered by O2 extraction; reversible hypocapnic vasoconstriction does not cause structural brainstem DTI remodeling without focal lesions. Vascular-disease OH (`PMID:38723328`) mismatches normotensive ME/CFS (58% normal HR/BP in `pmid:32140630`).
- **Unreplicated anchors:** Tilt CBF rests on one clinic (`pmid:32140630`, `pmid:33050553`); brainstem DTI rests on n=18 ICC (`pmid:34355438`, Fukuda-null), contested at rung 2.
- **Bridge gaps:** Hypocapnia is 20.6% (`pmid:17263876`) vs 82–100% CBF drops (`pmid:32140630`); VA sparing is n=6 (`PMID:22689443`), `PMID:25697830` tested acute hypotension, and stockings (`pmid:35056360`) implicate preload.

### Handwaving / physiological plausibility check
- Step 1 infers NTS/RVLM pathology from non-specific brainstem DTI/task fMRI (`pmid:34355438`, `pmid:31671321`, `pmid:38347875`), ignoring deconditioning and VA hypoplasia (`PMID:24980216`). Step 3 cannot reconcile opposite DTI (`pmid:34355438` vs `pmid:40624094`) or pons volumes (`pmid:36937672` vs `pmid:29021956`). Citations are clean (no treatment advice), but `pmid:32140630`/`pmid:17263876` are Fukuda while `pmid:34355438` was Fukuda-null.

### Conflicts with card `contradicts` studies
- **CBF card:** `pmid:16378795` (`contradicts`, n=58 vs 55) found less OI in CFS than controls (30% vs 48%). Nulls: `pmid:22180650` (CBFV change), `pmid:12593133` (CBFV despite lower PetCO2), `pmid:22850676`, `pmid:33585505` (CBF vs 7-day symptoms), `pmid:11150109`/`pmid:19912315`.
- **MRI card:** `pmid:40624094` (`contradicts`, rung 2 contested, n=43 vs 43) found *higher* brainstem AD (opposite `pmid:34355438`), null MD/FA/RD; `pmid:21560176` (`contradicts`, n=25 vs 25) found null volumes. `pmid:42539798` reported no brainstem cluster; `pmid:37331007`/`pmid:30497131` were null.

### Status verdict & rationale
- **Verdict:** `discarded`
- **Rationale:** Non-infarct oligemia causing brainstem DTI remodeling is physiologically implausible and collides with `pmid:40624094`, `pmid:21560176`, `pmid:16378795`, and `pmid:12593133`. Only the within-card VA-vs-ICA split (`K-017a`) survives.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-017a` | Re-analyse `pmid:32140630` tilt Doppler by vessel (%ΔVA vs %ΔICA, conductance), PetCO2-stratified, VA-hypoplasia-adjusted. | 2 | 2 | 3 | **7** | `pmid:32140630`; `NCT07963735`/`NCT06005246` |
| `K-017b` | Pair poikilocapnic/isocapnic tilt VA Doppler with brainstem DTI in CCC/ICC vs activity-matched controls. | 2 | 1 | 1 | **4** | New study (`NCT07256795` add-on) |

- **Biggest falsifying caveat (`K-017a`):** Preserved upright VA conductance rise or proportional VA/ICA drops across PetCO2 strata.
- **Biggest falsifying caveat (`K-017b`):** Null VA–DTI correlation or non-replication of brainstem DTI.
