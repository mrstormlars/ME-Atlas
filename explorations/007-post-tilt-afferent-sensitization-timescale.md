> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 007: Orthostatic Afferent Barrage and the 7-Day Post-Tilt Symptom Tail

| Field | Value |
|---|---|
| **ID** | `007` |
| **Title** | Orthostatic afferent barrage and the post-tilt symptom tail |
| **Lens** | Lens 3: Paradox & timescale |
| **Cards connected** | [`orthostatic-intolerance-cerebral-blood-flow`](../cards/orthostatic-intolerance-cerebral-blood-flow.yaml), [`autonomic-imbalance`](../cards/autonomic-imbalance.yaml) |
| **Target gap / untested link** | Symptoms still raised 7 days after one passive tilt, unrelated to the cerebral blood-flow fall (`pmid:33585505`); no card mechanism gives a multi-day tail from a brief orthostatic stress. |
| **Created** | 2026-12-06 |
| **Status** | `early_idea` |

## 1. Core idea (1 paragraph)

The contradiction sits inside one study: in 278 patients meeting both the CFS and ME criteria and 30 controls, pain, fatigue and concentration scores rose after a tilt and were **still raised at 7 days**, unrelated to the fall in cerebral blood flow (CBF) (`pmid:33585505`). A 26% CBF fall at the end of tilt (`pmid:32140630`) is assumed (unverified) to recover within minutes of lying down; the tail lasts days. We propose the days-long arm is **nociceptive-afferent**: dependent venous pooling with α1-adrenergically amplified vasoconstriction drives a metabolite barrage onto group III/IV muscle and fascial afferents, producing dorsal-horn sensitisation and peripheral cyclooxygenase-2/neurotrophin upregulation that decays over days. The tail should therefore track dependent hypoperfusion, not an equally large CBF fall without pooling.

## 2. Proposed mechanistic chain

`dependent pooling + α1-adrenergic vasoconstriction -> group III/IV afferent barrage (ASIC3 / P2X3 / TRPV1) -> dorsal-horn NMDA/BDNF sensitisation + peripheral COX-2/NGF -> 2–7 day symptom tail`

- **Step 1 (dependent hypoperfusion):** Tilt pools blood in dependent veins, unloads baroreceptors and raises sympathetic outflow; the cards record impaired post-exercise parasympathetic reactivation (`pmid:34640544`) and higher plasma norepinephrine in one unverified-definition study (`pmid:24493300`). Norepinephrine at smooth-muscle **α1A-adrenoceptors** (Gq/PLC/IP₃–Ca²⁺) holds dependent muscle and splanchnic perfusion low for the whole tilt; the dose variable is duration.
- **Step 2 (afferent barrage):** Interstitial H⁺, ATP and lactate in under-perfused muscle and fascia activate thin-fibre **group III/IV afferents** via **ASIC3**, **P2X3** and **TRPV1**. One tilt lowers **pressure pain thresholds** at finger and shoulder — unpooled sites — in patients but not controls (`PMID:32940215`), implying central amplification.
- **Step 3 (days-long maintenance):** Sustained C-fibre input drives dorsal-horn **NMDA-dependent** wind-up and spinal microglial **P2X4 → BDNF → TrkB** disinhibition, while peripheral **COX-2**-dependent **NGF** sensitises nociceptor terminals: intracutaneous NGF caused hyperalgesia lasting weeks in humans (`PMID:29140928`). No step is CBF-proportional — as `pmid:33585505` found.

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence:** Each upright episode re-triggers Step 2 inside the decay time of Step 3, so uprightness alone holds the state up.
- **Scope, stated honestly:** The card sets `explains_pem: false` and treats a passive tilt as orthostatic stress, **not** effort: this explains a *post-orthostatic* tail, not PEM. Rival arm: CBF was still reduced 5 minutes post-tilt (`PMID:34667909`), far short of 7 days.

## 4. Falsifiable prediction and concrete study design

- **Primary prediction:** In CCC/ICC patients, the 7-day symptom area under the curve after orthostatic challenge correlates with calf deoxygenation and the 24–48 h pressure-pain-threshold fall, **not** with the CBF fall.
- **Concrete design:** Three conditions, randomised, ≥14 days apart, patients and sedentary controls: **(i)** 30-minute 70° head-up tilt; **(ii)** supine paced hyperventilation titrated by end-tidal CO₂ to each participant's own CBF fall from (i) — the same CBF fall **without** pooling; **(iii)** supine rest. Measures: Doppler CBF, end-tidal CO₂, calf near-infrared spectroscopy, serial pressure pain thresholds, daily symptom scales to 7 days.
- **Supports:** symptoms and thresholds move far more after (i) than (ii) ≈ (iii), scaling with deoxygenation, not ΔCBF.
- **Refutes:** (ii) reproduces the tail (the CBF fall suffices), **or** (i) ≈ (iii) at 7 days, **or** thresholds recover by 24 h.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources:** **UK ME/CFS Biobank** and **searchMECFS** hold biospecimens, **AusME Registry and Biobank** also clinical data; whether any holds tilt, CBF or sensory-testing records is **not stated in the registry and must be confirmed**.
- **Trials:** `NCT07963735` (observational, autonomic function in CFS, `NOT_YET_RECRUITING`) could carry the threshold add-on.

## 6. Literature reality check (verified fetched records)

### 6a. ME/CFS overlap check

PubMed searches run 2026-12-06, each `(chronic fatigue syndrome[tiab] OR myalgic encephalomyelitis[tiab])` plus: `(quantitative sensory testing[tiab] OR pressure pain threshold*[tiab])` returned 20 records; `hypocapnia[tiab] AND (tilt[tiab] OR cerebral blood flow[tiab])` returned 5; `(nerve growth factor[tiab] OR NGF[tiab])` returned 4 — none testing a CBF-matched condition.

- `PMID:32940215` — *Orthostatic stress testing in myalgic encephalomyelitis/chronic fatigue syndrome patients with or without concomitant fibromyalgia: effects on pressure pain thresholds and temporal summation* (2021): 248 patients, 22 controls; thresholds fell post-tilt in patients only. **The immediate step is already shown; untested are the multi-day decay and the CBF-matched control.**
- `PMID:34667909` — *Cerebral blood flow remains reduced after tilt testing in myalgic encephalomyelitis/chronic fatigue syndrome patients* (2021).

### 6b. Non-ME/CFS bridge support

**Healthy human volunteers, skin; not ME/CFS:** `PMID:29140928` — *Nerve growth factor locally sensitizes nociceptors in human skin* (2018).

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- That ASIC3, P2X3 and TRPV1 are the transducers engaged by *orthostatic* under-perfusion, and that interstitial pH/ATP shifts during passive tilt suffice to recruit them.
- The spinal P2X4 → BDNF → TrkB step, dorsal-horn wind-up, their multi-day decay constants, and whether a COX-2/NGF arm is inducible by hypoperfusion at all.
- That paced hyperventilation can reproduce a tilt-induced CBF fall (the CO₂–CBF relation is not re-verified here).

## 8. Devil's Advocate review (independent)

### Strongest objections
- Paradox and Step-2 anchor are one unreplicated clinic: `pmid:33585505`, `PMID:32940215` — *Orthostatic stress testing in myalgic encephalomyelitis/chronic fatigue syndrome patients with or without concomitant fibromyalgia: effects on pressure pain thresholds and temporal summation* (2021).
- There, wind-up — Step 3's own readout — did **not** change post-tilt, and thresholds fell at finger and shoulder, non-dependent sites, excluding dependent-muscle COX-2/NGF.
- No sham arm; control fatigue *fell* by day 7; that null is "data not shown".

### Handwaving / physiological plausibility check
- Tilt *raises* dependent capillary pressure, and resting muscle makes little H+/ATP/lactate; ASIC3/P2X3/TRPV1 need contraction with near-occlusion ischaemia. Perfusion and alpha1 tone unmeasured; decay constants curve-fitted; P2X4-BDNF-TrkB rodent, uncaveated; the NGF record is intradermal exogenous NGF.
- "Minutes" fails on Section 6a's own post-tilt record: -16% at 5 min, hypocapnia-independent, voiding the CBF-matched hyperventilation arm.

### Conflicts with card `contradicts` studies
- `pmid:16378795`: instability 30% of patients vs 48% of controls; `pmid:11150109` fludrocortisone null counts against pooling; `pmid:12593133` no CBF difference.
- `autonomic-imbalance` contested at rung 3 (`pmid:9505867`, `pmid:9430800`, `pmid:34970156`, `pmid:29855991`: no HRV difference); alpha1 rests on `pmid:24493300` alone (`context`, adolescents, unverified), whose clonidine cut norepinephrine without benefit.

### Status verdict & rationale
- **Verdict:** `early_idea`
- **Rationale:** Real timescale gap, but the measured step was flat; sensitised sites non-dependent, no kinetic constant derived, the three-arm design unblindable and CO2-confounded.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-007a` | Independent CCC/ICC group: are pressure pain thresholds still below baseline 24–48 h and 7 days post-tilt versus randomised supine rest? | 2 | 2 | 2 | **6** | `NCT07963735` add-on |

- **Biggest falsifying caveat (`K-007a`):** thresholds at baseline by 24 h, or equal falls after supine rest.

*(post-review hygiene fix: `NCT07312409` removed from Section 5; `registry/trials.yaml` lists it as a taurine-supplementation study with `mapping: rejected`, as the reviewer noted. Section 1 reworded: the card supports the 26% fall at the end of tilt for `pmid:32140630`, not its reversal on lying down, which is now marked as an unverified assumption.)*
