> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 008: The Day-2 Lactate-per-Watt Sign Reversal as a Disposal Defect

| Field | Value |
|---|---|
| **ID** | `008` |
| **Title** | Day-2 lactate-per-watt sign reversal as impaired disposal |
| **Lens** | Lens 3: Paradox & timescale |
| **Cards connected** | [`impaired-energy-production-after-exertion`](../cards/impaired-energy-production-after-exertion.yaml), [`autonomic-imbalance`](../cards/autonomic-imbalance.yaml) |
| **Target gap / untested link** | Lactate per watt rose in patients and **fell** in controls on the second test (`pmid:31161646`), yet phosphocreatine recovery did not change 2 days after exertion (`pmid:8618560`). |
| **Created** | 2026-12-06 |
| **Status** | `early_idea` |

## 1. Core idea (1 paragraph)

Measures on `impaired-energy-production-after-exertion` point opposite ways over the same 24–48 h: blood lactate per watt **rose** in 18 patients meeting the Canadian Consensus Criteria and **fell** in 15 controls from test 1 to test 2 (`pmid:31161646`, an unrepeated early signal); in one pilot workload fell on day 2 while oxygen use **rose** (`pmid:28782878`); and phosphocreatine recovery did not fall further 2 days after maximal exertion (`pmid:8618560`). None of that fits a deepening mitochondrial block. We propose a **lactate disposal** defect: the controls' fall reflects rapid up-regulation of muscle monocarboxylate transport, absent in ME/CFS, with inter-organ uptake further limited by α1-adrenergic vasoconstriction.

## 2. Proposed mechanistic chain

`day-1 exertion -> failed MCT1 up-regulation + sympathetically limited splanchnic/inactive-muscle perfusion -> lower lactate clearance on day 2 -> higher lactate per watt, unchanged oxidative capacity`

- **Step 1 (the normal adaptation, and its failure):** Roughly half the lactate of heavy exercise is reconverted to glycogen in muscle during recovery, hepatic uptake about a tenth (`PMID:3733622`); seven days of cycling raises muscle **MCT1**, lowering femoral venous lactate per unit muscle lactate (`PMID:9458754`). A single bout plausibly shifts **SLC16A1 (MCT1)**/**SLC16A3 (MCT4)** trafficking and **LDH-B** uptake the same way — the controls' fall, absent here.
- **Step 2 (perfusion-limited disposal):** The sinks — liver (pyruvate carboxylase/PEPCK), heart, kidney cortex, inactive oxidative muscle — are flow-dependent (`PMID:3733622`). With impaired post-exercise parasympathetic reactivation (`pmid:34640544`) and higher plasma norepinephrine in one unverified-definition cohort (`pmid:24493300`), **α1A-adrenoceptor** constriction would hold them under-perfused for hours, lowering clearance without touching mitochondria. High lactate need not imply impaired oxidation: in mitochondrial myopathy, production was several-fold higher yet muscle oxidised lactate as well as controls (`PMID:23838278`); on the card, phosphocreatine recovery does not worsen after exertion (`pmid:8618560`) and blood-cell oxidative phosphorylation was normal (`pmid:20937116`).

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence:** Autonomic tone and transporter expression are states, not events, so no persisting pathogen is needed; each exertion resets the worst-clearance window.
- **Scope, stated honestly:** The card sets `explains_pem: false` — nothing on it links oxygen use or work to symptoms after exertion — so this explains the **measured day-2 physiology**, not the symptom cascade. Rung 3 is contested: a Fukuda study of 58 patients and 25 controls found no day-2 change (`pmid:42212259`), so the design tests the sign reversal first.

## 4. Falsifiable prediction and concrete study design

- **Primary prediction:** At matched power on day 2, lactate disappearance (Rd) and clearance fall in patients and rise in controls, while appearance (Ra) changes little and the phosphocreatine recovery constant is unchanged.
- **Concrete design:** CCC/ICC patients and sedentary controls, two cycle tests 24 h apart; both days a primed continuous stable-isotope lactate tracer with arterialised sampling for Ra/Rd at matched submaximal steps, femoral arterio-venous lactate differences, indocyanine-green splanchnic flow, and ³¹P spectroscopy of phosphocreatine recovery before and 24 h after.
- **Supports:** a group × day interaction, ΔRd negative in patients and positive in controls, scaling with splanchnic flow, phosphocreatine kinetics flat.
- **Refutes:** equal ΔRd with the rise explained by higher Ra (production defect), **or** a lengthened phosphocreatine constant (oxidative lesion), **or** no lactate-per-watt rise on replication.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources:** **mapMECFS** is registered as holding clinical data, **UK ME/CFS Biobank**, **searchMECFS** and **AusME Registry and Biobank** biospecimens; whether any holds two-day exercise-test data is **not stated in the registry and must be confirmed**.
- **Trials:** `NCT03675087` (observational exercise response in ME/CFS, `RECRUITING`) and `NCT07491315` (post-exertional symptom exacerbation after an exercise test, `RECRUITING`) could host serial lactate sampling; `NCT07925944` (`ACTIVE_NOT_RECRUITING`) couples mitochondrial and autonomic measures.

## 6. Literature reality check (verified fetched records)

### 6a. ME/CFS overlap check

PubMed searches run 2026-12-06, each `(chronic fatigue syndrome[tiab] OR myalgic encephalomyelitis[tiab])` plus: `lactate[tiab] AND (clearance[tiab] OR kinetics[tiab] OR turnover[tiab])` returned 1 record, a review — **no tracer-based lactate kinetic study in ME/CFS**; `near-infrared spectroscopy[tiab] AND (muscle[tiab] OR calf[tiab] OR quadriceps[tiab])` returned 1:

- `PMID:14578362` — *Muscle metabolism with blood flow restriction in chronic fatigue syndrome* (2004): hyperaemic flow under cuff occlusion was reduced and oxygen-saturation recovery slower in 19 patients than 11 controls, phosphocreatine recovery not different.

### 6b. Non-ME/CFS bridge support

All **human, non-ME/CFS**: `PMID:3733622` — *Disposal of lactate during and after strenuous exercise in humans* (1986), 7 trained subjects; `PMID:9458754` — *Short-term training increases human muscle MCT1 and femoral venous lactate in relation to muscle lactate* (1998), 7 subjects; `PMID:23838278` — *Lactate metabolism during exercise in patients with mitochondrial myopathy* (2013), a different disease.

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- That a **single** bout, not days of training, shifts MCT1/MCT4 trafficking or LDH isoform activity within 24 hours, producing the controls' day-2 fall.
- That splanchnic and inactive-muscle perfusion stays depressed for 24 h after exertion, with α1A-adrenoceptor tone limiting, and that a disposal change big enough to move lactate per watt is within tracer precision.

## 8. Devil's Advocate review (independent)

### Strongest objections
- **The denominator moves.** `pmid:31161646`: threshold power fell in patients only, so equal day-2 watts sit at higher relative intensity — lactate per watt rises with disposal unchanged.
- **Uncontrolled paradox arm:** `pmid:8618560` retested 14 patients, no controls (`context`), found *lower* baseline oxidative capacity — dropped here.
- **Unrepeated, `mixed`** (n=18/15); `pmid:42212259` found no day-2 change. Day-1 glycogen depletion in controls is unexcluded; definitions drift across four cohorts, one `unverified` (`pmid:28782878`).

### Handwaving / physiological plausibility check
- **Stoichiometry:** per `PMID:3733622` hepatic uptake is a tenth of disposal, half reconverted in muscle; α1A constriction cannot shift lactate per watt.
- **MCT1 timescale asserted:** `PMID:9458754` is 7 days' training, 7 subjects; `pmid:34640544` covers minutes post-exercise, not 24 h; `pmid:24493300` adolescents, `unverified`.

### Conflicts with card `contradicts` studies
- `pmid:42212259` (contests rung 3) removes the effect explained. `pmid:34970156`: resting variability no different, heart-rate recovery unchanged day 1 to 2; `pmid:9505867`, `pmid:9430800`, `pmid:29855991` null.

### Status verdict & rationale
- **Verdict:** `early_idea`
- **Rationale:** Specific mediators, untested kinetics; but the perfusion arm is too small, the MCT1 timescale unsupported, the autonomic arm contradicted, the signal unrepeated.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

| Kernel ID | Distilled testable kernel | Novelty (1–3) | Plaus. (1–3) | Testab. (1–3) | Total (3–9) | Low-barrier data / trial hook |
|---|---|---:|---:|---:|---:|---|
| `K-008a` | Does the lactate-per-watt reversal (`pmid:31161646`) survive sampling matched to each day's own gas exchange threshold? | 2 | 2 | 2 | **6** | Lactate add-on to `NCT03675087` |
| `K-008b` | Lactate decay half-time at matched end-exercise lactate, day 1 vs 2, with indocyanine-green splanchnic flow. | 2 | 1 | 2 | **5** | `NCT07925944`; else new study |

- **Biggest falsifying caveat (`K-008a`):** identical lactate-intensity relationships on both days at equal relative intensity.
- **Biggest falsifying caveat (`K-008b`):** unchanged day-2 decay half-time, or decay unrelated to splanchnic flow.
