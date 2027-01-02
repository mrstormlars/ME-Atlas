# Ground rules for judging the evidence (draft, rev. 4)

Written 2026-12-22 · Revised 2027-01-02 after medical-reader review and an independent method review · Status: draft, not locked or in use. Written with AI. **No medical or research expert has approved these rules.** Once approved by a person with medical training, they will replace the 0–5 ladder ME Atlas uses today, which mostly rewards findings for being reported and repeated.

## What ME Atlas is (and is not)

ME Atlas collects published research on what may cause ME/CFS and the biological mechanisms or abnormalities found in patients. Each hypothesis has its own page, called a **card**, which lists the studies behind it and shows how far the evidence goes. There are 20 cards today. The site is paused while these rules are worked out.

ME Atlas **never gives treatment advice**. Studies of symptom relief alone (without testing a causal hypothesis) are outside v1 scope. Intervention trials are included only when they test a proposed causal mechanism (such as B-cell depletion for autoimmunity). Objective abnormalities in patients — for example in PEM or POTS — are included and valued in their own right even when they do not establish the root cause.

## The four steps, in order

1. **Choose 2–4 key findings.** For each hypothesis, list the few findings it stands or falls on, marked **Core** (necessary) or **Supporting**.
2. **Grade each key finding.** Check each study against five observable criteria and assign a finding level (**A**, **B**, **C**, or **Not confirmed**).
3. **Ask what the finding says about cause.** A solid finding may still be an effect of being ill.
4. **Group the hypothesis.** Place the hypothesis in one of four overview groups that follow mechanically from steps 2 and 3.

## Step 1: Which findings does the hypothesis stand or fall on?

A hypothesis is an explanation, such as "ME/CFS is an autoimmune disease". A finding is something a study can observe, such as "patients have more of antibody X" or "patients improve when B cells are depleted".

Each hypothesis has **2 to 4 key findings**, chosen before any study is judged so the choice is not coloured by the results. Each key finding is labelled:
- **Core:** a finding the hypothesis would be in serious trouble without.
- **Supporting:** an important piece of evidence whose failure weakens, but does not refute, the hypothesis on its own.

AI proposes the key findings and their labels; a person with medical training approves them before step 2 starts.

## Step 2: How solid is the finding?

Each study is first structured using **PICO / PECO** — the standard evidence-synthesis framework (**P**opulation, **I**ntervention or **E**xposure, **C**ontrol/Comparator, **O**utcome; *PICO* for intervention trials, *PECO* for observational and biomarker studies). This gives AI agents and readers a consistent summary format that maps directly onto the five quality checks below.

Each study is checked on points 1 to 5. Possible answers are `yes`, `no`, `not stated` (never counts as `yes`), `paywall – full text needed` (when full text is behind a paywall and the point cannot be read from the abstract or public trial registry — also never counts as `yes`), and — for point 3 only — `needs medical review` (with a logged reason). Point 6 looks across independent studies.

**Full-text requirement:** Because points 2 to 5 rarely appear in an abstract, ME Atlas fetches all legally available open full texts (Europe PMC, PubMed Central, Unpaywall) and public trial registrations (ClinicalTrials.gov for RCTs) before judging a study. When a study that could change a finding's level is behind a paywall, unreadable points are marked `paywall – full text needed` (distinct from `not stated` in a full text) so a medical reviewer with institutional access — or the study's authors — can verify only the specific points that matter.

1. **Right patients.** The case definition requires post-exertional malaise (PEM).
2. **Fair comparison.** Controls are similar in age and sex. **Activity-matched (sedentary) controls are required by default**, with an explicit exception list: genetic studies, studies where activity itself is the outcome, and any other exception approved in writing by the medical reviewer in step 1. In an intervention trial, participants were randomised; observational studies (case-control or cross-sectional) are not expected to be randomised.
3. **Adequate sample size.** The patient count (`n` in the measurement itself) is always shown prominently. The answer is `yes` if the study has a **pre-registered power calculation**, or meets the **default threshold for its design** (case-control / biomarker: `n >= 50` patients; randomised trial: pre-registered primary outcome and power calculation). Below the threshold, the default is `no`, unless flagged `needs medical review` (with a written reason, e.g. a demanding physiological assay with a large, precise effect) for the medical reviewer to decide.
4. **Analysis decided beforehand.** Before seeing the results, the researchers decided what to measure as the main outcome and how to test it (registered protocol or pre-specified analysis). If many outcomes were tested without such a plan, the result still holds after correction for multiple testing.
5. **Blinding and batch control.** Those who measured or assessed the outcome did not know who was a patient or who received the intervention. For automated or objective laboratory assays (including genotyping), this point is met only if patient and control samples were handled comparably with respect to **batch effects** (e.g. interleaved/randomised across plates or runs, or explicitly controlled for batch).
6. **Independent replication.** At least two independent research groups (no shared authors or cohorts) found the same result, in the same direction, with a comparable measurement.

### Evidence levels for each key finding

ME Atlas adapts the A/B/C evidence-level structure developed by the **ACC/AHA and ESC** (which distinguishes multiple independent studies, a single large study, and smaller or preliminary studies) to causal and mechanistic research. Unlike ACC/AHA/ESC and GRADE, ME Atlas does not issue clinical recommendations.

| Level | Meaning | When |
| --- | --- | --- |
| **Level A** | **Solid, replicated** | At least **two independent studies** both meet points 1, 2, 4 and 5 (and at least one meets point 3) with a comparable measurement in the same direction, and no equally good or better study fails to find it. |
| **Level B** | **Solid, single large study** | **One large, well-designed study** meeting points 1 to 5 found it, and no equally good or better study fails to find it. "Large" is defined per design: a genome-wide study (GWAS) with an internal replication/validation cohort, a pre-registered RCT with a power calculation, or an observational study with `n >= 200` patients (preferably multicentre). Always labelled *"not yet independently replicated"*, so costly studies are not penalised for slow replication. |
| **Level C** | **Uncertain / preliminary** | Everything else — smaller studies, studies missing one or more of points 1 to 5, equally good studies that disagree, or cases where a large null study with a comparable measurement lacks a stated PEM case definition (see note below). Most findings are expected to land here. |
| **Not confirmed** | **Did not hold up when tested better** | A study **better** than those that found the effect tested a **comparable measurement** and did not find it. |

- **"Better"** means more of points 1 to 5 met; if equal, the larger study. The number of papers never counts.
- **Large null studies without a stated PEM case definition:** A study with point 1 = `not stated` cannot alone produce *Not confirmed* (a broad or unspecified patient group can dilute a real ME/CFS signal). However, if it is large and uses a comparable measurement, it is shown prominently side by side and holds the finding at **Level C (Uncertain)** until a study with a PEM-requiring definition settles it.

## Step 3: Does it say anything about cause?

| Answer | Meaning |
| --- | --- |
| **Difference only** | Patients differ from others (for example on a biomarker, PEM response, or orthostatic measure). It may be a cause, an effect of being ill, or neither. A solid difference still has real value for understanding symptoms and mechanisms even when the root cause is unknown. |
| **Comes before the illness** | Present before illness onset, such as an inherited genetic variant or a prospectively followed infection. May add to risk; does not by itself show the mechanism. |
| **Tested by changing it** | A randomised, controlled trial altered the target to test a causal hypothesis. The card states whether patients improved, including when they did not. |

## Step 4: Overview grouping of hypotheses

Hypotheses themselves are hard to rank on a single scale, while the evidence for individual key findings can move up or down over time. To give patients, carers and researchers a clear overview without overstating what is known, each hypothesis is placed in one of four ordered groups derived from steps 2 and 3:

| Group | When |
| --- | --- |
| **1. Evidence points towards cause** | At least one key finding is **Level A or B**, it *comes before the illness* or *changing it in a controlled trial made patients better*, and no **Core** key finding is *Not confirmed*. |
| **2. Solid difference, cause not shown** | At least one key finding is **Level A or B** showing a difference in patients, and no **Core** key finding is *Not confirmed*. |
| **3. Uncertain** | No key finding has reached Level A or B yet, and no key finding is *Not confirmed*. |
| **4. Weakened** | A **Core** key finding is *Not confirmed*, or no key finding has reached Level A or B and at least one key finding is *Not confirmed*. |

- **Core vs. Supporting failures:** If a **Core** key finding is *Not confirmed*, the hypothesis moves to Group 4 (even if another key finding holds up, which is noted explicitly). If a **Supporting** key finding is *Not confirmed* while another key finding reaches Level A or B, the hypothesis keeps its group and carries a prominent **Mixed evidence** flag explaining which finding held up and which was not confirmed.
- **Single-study marker:** Any Group 1 or Group 2 placement based on Level B carries the visible tag *"single unreplicated study"*.
- Within a group the order is alphabetical. The group shows how far the evidence carries today, not how likely the hypothesis is to be right.

## What each card shows

- Studies for and against side by side, with null studies given the same space, showing patient count (`n`) and effect size / confidence interval wherever the source reports them.
- What large reviews concluded, with their own weaknesses. A review never decides a level.
- **Preprints, treated symmetrically:** Preprints may count both for and against a finding (including towards Level A, Level B, or *Not confirmed*). Any level that rests on a preprint is clearly labelled **`provisional (preprint, version and date)`**, locked to that version, and automatically re-evaluated when the peer-reviewed article is published or the preprint is withdrawn.

## Who does what

AI proposes the 2–4 key findings (with Core/Supporting labels) and fills in points 1 to 5 for each study with quotes and numbers from the source. Code checks that every quote exists and computes the finding level and group from the checked fields. A person with medical training approves the key findings and exceptions before step 2, resolves any `needs medical review` flags on sample size, and reviews the finished card before publication.

## Questions for the medical reader

1. **Readability & example card:** Does the redesigned, three-layer example card for autoimmunity / B cells (with RituxME) read clearly for both clinicians and patients, and do the key findings and Group 4 outcome look reasonable?
2. **Sample size & capacity:** Does the default threshold (`n >= 50`, `n >= 200` for Level B) combined with `needs medical review` (and `paywall – full text needed` on decisive studies) feel workable without putting too much manual judgement on you?

## Pilot

Before locking the rules, one draft example card (`autoimmunity-autoantibodies-b-cells`, including the rituximab trials) is prepared with AI-proposed key findings so the medical reader can see the rules in action. Once the rules are approved and locked, the formal pilot runs on three cards: inherited genetic risk, autoimmunity (with the rituximab trials, also checked by a reader without connection to those trials) and reduced NK cell function. If a rule turns out to be wrong during the pilot, the change is written down with the reason and all three cards are judged again.
