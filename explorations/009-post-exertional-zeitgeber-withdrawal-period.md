> [!WARNING]
> **Exploratory research lead — NOT graded evidence, NOT audited, NOT medical or treatment advice.**
> This document is a speculative hypothesis-generation note kept strictly separate from `cards/` and the ME Atlas website.

# 009: Post-Exertional Zeitgeber Withdrawal and the >24 h Rest-Activity Period

| Field | Value |
|---|---|
| **ID** | `009` |
| **Title** | Post-exertional zeitgeber withdrawal and the rest-activity period |
| **Lens** | Lens 3: Paradox & timescale |
| **Cards connected** | [`circadian-rhythm-disruption`](../cards/circadian-rhythm-disruption.yaml), [`impaired-energy-production-after-exertion`](../cards/impaired-energy-production-after-exertion.yaml) |
| **Target gap / untested link** | A rest-activity period beyond 24 hours after a maximal treadmill test in patients only (`pmid:12213500`), with reduced light exposure (`pmid:42399727`) but nulls for the clock itself (`pmid:9513740`). |
| **Created** | 2026-12-06 |
| **Status** | `discarded` |

## 1. Core idea (1 paragraph)

`circadian-rhythm-disruption` holds a sign pattern rarely read together: the pacemaker's own measures are largely normal — unchanged amplitude, mean and timing of the core temperature rhythm and melatonin onset (`pmid:8842569`), normal core temperature (`pmid:9513740`), no disturbance in an activity-matched cohort (`pmid:21532961`) — while *entraining input* is reduced: less light exposure, lower light-dark amplitude, lower activity (`pmid:42399727`). Against that, one small study found the rest-activity period lengthening beyond 24 hours after a maximal treadmill test in 10 patients, not 6 controls (`pmid:12213500`, definition unverified). Since the intrinsic human period averages just over 24 hours (`PMID:10381883`), a longer period is what weakened zeitgebers produce, not a broken clock. We propose post-exertional exacerbation acts as acute **zeitgeber withdrawal**: recumbency and dimness cut photic and non-photic signals at once.

## 2. Proposed mechanistic chain

`exertion -> recumbency and dimness -> reduced melanopic drive (OPN4 -> retinohypothalamic tract -> SCN) + withdrawn non-photic input (intergeniculate leaflet NPY, raphe 5-HT) -> weakened entrainment -> period drifts toward the intrinsic >24 h value`

- **Step 1 (exertion -> behavioural collapse):** On the exertion card, 78 patients took about 12.7 days on average to recover from a two-day exercise test against 2.1 days for 64 controls (`pmid:36984572`): a week of near-bed-rest is an exposure change, not only a symptom, and daytime light is already low (`pmid:42399727`).
- **Step 2 (light and activity -> SCN input):** Photic drive reaches the suprachiasmatic nucleus via **melanopsin (OPN4)** retinal ganglion cells and the retinohypothalamic tract, non-photic drive via **intergeniculate leaflet (NPY)** and **median raphe (5-HT)** projections; timed exercise shifts melatonin onset along a phase-response curve in healthy men (`PMID:12571075`).
- **Step 3 (weak entrainment -> longer period):** With the intrinsic period above 24 hours (`PMID:10381883`), entrainment needs a daily corrective phase advance; cut it and the rhythm lengthens and delays — the direction `pmid:12213500` found.

## 3. Fit with ME/CFS chronicity and PEM

- **Persistence:** The loop is behavioural and needs no persisting pathogen: each crash lowers light and activity, the drift worsens sleep timing, and the next crash precedes re-entrainment.
- **Scope, stated honestly:** The card sets `explains_pem: false`, and this does **not** explain the 12–48 h PEM cascade — only a slower timing drift over days. The anchor is weak (10 patients, 6 controls, unverified definition); the activity-matched null (`pmid:21532961`) fits the lead, since matching on activity removes the proposed cause.

## 4. Falsifiable prediction and concrete study design

- **Primary prediction:** After one standardised submaximal exertion challenge, the lengthening of the rest-activity period over 7 days is **mediated** by the fall in melanopic light dose and activity counts; with light and posture constant it does not lengthen.
- **Concrete design:** CCC/ICC patients and step-count-matched sedentary controls, 14 days of wrist actigraphy with chest-worn melanopic dosimetry around one challenge, plus dim-light saliva melatonin onset on days 0, 3, 7 and 14; a second arm repeats the challenge with light and out-of-bed times held constant (an experimental control, not a therapy).
- **Supports:** period lengthening and melatonin delay in patients only, mediated by the light/activity fall, absent in the constant-exposure arm.
- **Refutes:** melatonin onset drifts equally with light and out-of-bed times constant (an intrinsic clock change), **or** no period change on replication, **or** equal drift in activity-matched controls.

## 5. Overlap with existing ME/CFS data resources and ongoing trials

Checked against `registry/resources.yaml` and `registry/trials.yaml`:

- **Resources:** **AusME Registry and Biobank** is registered as holding biospecimens, clinical data and questionnaires, **mapMECFS** clinical data, **UK ME/CFS Biobank** and **searchMECFS** biospecimens; whether any holds actigraphy or light data is **not stated in the registry**.
- **Trials:** `NCT07545499` (observational, circadian-based physical function in post-COVID syndrome, `RECRUITING`) is the closest host for an actigraphy-plus-dosimetry add-on, though not ME/CFS-specific.

## 6. Literature reality check (verified fetched records)

### 6a. ME/CFS overlap check

PubMed search `(chronic fatigue syndrome[tiab] OR myalgic encephalomyelitis[tiab]) AND (actigraphy[tiab] OR rest-activity[tiab] OR circadian[tiab]) AND (exercise[tiab] OR exertion[tiab])` run 2026-12-06 returned 9 records, including the card's anchor (`pmid:12213500`) and a review calling the circadian evidence inconclusive. **None tests whether a post-exertional period change is mediated by light and activity exposure, or reports a dim-light melatonin onset around exertion.**

### 6b. Non-ME/CFS bridge support

Both **human, non-ME/CFS**: `PMID:10381883` — *Stability, precision, and near-24-hour period of the human circadian pacemaker* (1999), intrinsic period averaging 24.18 h under controlled light; `PMID:12571075` — *Exercise elicits phase shifts and acute alterations of melatonin that vary with circadian phase* (2003), healthy men.

## 7. Unverified general medical knowledge & speculative reasoning

> Everything below comes from model reasoning and is **not** backed by a fetched record in this session. Treat every claim here as unverified until checked against primary literature.

- That the melanopsin/retinohypothalamic, intergeniculate-leaflet NPY and raphe serotonergic pathways are the channels whose withdrawal drives the period change, with a dose-response steep enough over one week, and that inactivity also reorganises peripheral clock genes.
- That a crash cuts light dose and activity enough to matter, that one week of actigraphy can detect the period change, and that the reported lengthening is not an artefact of fragmented activity.

## 8. Devil's Advocate review (independent)

### Strongest objections
- `pmid:12213500` (10 vs 6, unverified definition, `context`) measures no pacemaker period: its "period" is the peak lag of a sliding autocorrelation of activity counts, which flattened post-crash activity shifts by itself.
- At 24.18 h intrinsic (`PMID:10381883`), unentrained drift over 6 days totals ~1 h, too small for the claimed lengthening.
- Weak zeitgebers do not free-run a home clock: partial entrainment delays phase at 24 h; escape needs sub-threshold light, unreached indoors. `pmid:42399727`: stability unchanged.

### Handwaving / physiological plausibility check
- OPN4/RHT, IGL-NPY, raphe 5-HT: no dose-response; direct photic manipulation (`pmid:12423324`) barely moved temperature phase.
- Sign problem: exercise is itself a non-photic zeitgeber (§6b) — an acute phase shift, not withdrawn entrainment.
- Citation hygiene: "near-bed-rest" rests on `pmid:36984572` — self-reported recovery (`context`), not light; ICC versus unverified definitions.

### Conflicts with card `contradicts` studies
- `pmid:9513740`, `pmid:11318826`: normal core-temperature phase and amplitude — what a longer period must perturb; `pmid:8842569`: normal melatonin onset.
- `pmid:21532961` (activity-matched) saw no disturbance; matching activity standardises neither light nor posture, so not support; rung 3 contested (`pmid:42212259`: no second-day fall).

### Status verdict & rationale
- **Verdict:** `discarded`
- **Rationale:** An artefact-prone `context`-grade autocorrelation measure, a mechanism far too weak, and a null photic manipulation on the card.

### Distilled testable kernels & triage scores (3–9)
*Assigned only by the independent Devil's Advocate (internal triage only, not evidence grading; tie-break: Plausibility, Novelty, Kernel ID).*

|Kernel ID|Distilled testable kernel|Novelty (1–3)|Plaus. (1–3)|Testab. (1–3)|Total (3–9)|Low-barrier data / trial hook|
|---|---|---:|---:|---:|---:|---|
|`K-009a`|In existing ME/CFS actigraphy-plus-light series: does a day's light dose predict next-day sleep timing within-person? No challenge, no period estimate.|2|2|2|**6**|**AusME Registry and Biobank**, **UK ME/CFS Biobank**, **mapMECFS** (actigraphy not stated); `NCT07545499`|
|`K-009b`|Dim-light melatonin onset at days 0, 3, 7 after one submaximal challenge, CCC/ICC versus step-matched controls, replacing the autocorrelation period.|2|2|1|**5**|New study required; `NCT07545499` could host dosimetry|

- **Biggest falsifying caveat (`K-009a`):** no within-person light-dose/next-day-timing link removes the last entrainment arm.
- **Biggest falsifying caveat (`K-009b`):** melatonin onset unchanged while the autocorrelation period lengthens: a fragmentation artefact.

*(post-review hygiene fix: `NCT05719493` removed from Section 5; `registry/trials.yaml` lists it as an interventional study, and the registry does not state that it holds actigraphy. Kernel table headers aligned with `TEMPLATE.md`; scores unchanged.)*
