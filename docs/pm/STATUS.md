# Status

Last updated: 2027-01-02

The history of how the project got here is in `docs/pm/DECISIONS.md` and the git log; this file says only where it stands and what is open.

## Where we stand

- **Visit counter (live since 2026-11-19, pull request 106).** The Pages build adds a cookieless GoatCounter script (`--goatcounter me-atlas`, never in draft or local builds) and one sentence in the methods text; see `docs/site.md`. The founder reads the numbers at `me-atlas.goatcounter.com` and confirmed on 2026-11-19 that a visit was counted. Idea I-09 is on hold, and no further idea is picked until the counter has gathered some weeks of numbers (DECISIONS 2026-11-19).
- **Site text and spec brought in line (2026-11-17).** The methods text, the Norwegian text, the site strings, the README and the functional spec now describe the current state: every card was audited as a whole by two auditor runs, first publication, correction rounds, the wording-only fix and link rounds are described, no external reviewer has been recruited, and the change log page no longer promises who decided a change. The trial period of four weekly runs is ended (DECISIONS 2026-11-17).
- **Links.** 52 links on the published cards. All eleven links removed in the correction rounds of 2026-11-14/15 were tried again through the link round (DECISIONS 2026-11-16) except `gut-microbiome` → tryptophan-kynurenine metabolism, which no cached record states; ten are back, each with two agreeing audits (trails `audits/2026-11-16-<slug>-links*.yaml`): small fibre neuropathy and endothelial dysfunction → orthostatic intolerance (step 1); brain MRI → cognitive impairment (step 2); HPA axis → sleep disturbance, cognitive impairment and the open question "what keeps it going" (step 1); gut microbiome → gastrointestinal symptoms and cognitive impairment (step 2), neuroinflammation and oxidative-nitrosative stress (step 1). Their Norwegian is in `translations/nb/`.
- **Full text (2026-11-27, DECISIONS 2026-11-27).** Full text can now be found by three routes: a targeted list of studies that need one, with hand-saved PMC pages taken in by `fulltext needs` / `import-saved` (pull request 114); open PDFs through Unpaywall, whose case-definition quotes the founder confirms by hand in `confirmations/pdf-quotes.yaml` (pull request 115); and a cheap scan (`fulltext scan-plan` / `scan-record`, agent `fulltext-scanner`) that compares a card with the full texts of its studies and flags only the cards worth a correction, which then take the upgrade variant of the correction path (pull request 118). The first scan covered 39 studies on 17 cards and flagged 16 cards. Two correction rounds followed. The first (pull request 119) published 8 cards and left 2 unchanged. The second (pull request 122, last attempt) published 3 more: brain MRI, now n=44/26 from the full text; inherited genetic risk; and herpesvirus reactivation. The three cards it held back were tried again on 2026-11-28 after the fixes below (pull request 129, founder rulings 2026-11-28): `infection-trigger` and `oxidative-nitrosative-stress` were published at tier 2 in a third attempt, and `autonomic-imbalance` in a fourth, after pull request 130 gave agents the reference list of a full text. All 16 flagged cards are now settled: 14 corrected, 2 unchanged. The diagnostic-marker badge now needs an independent research group (pull requests 120 and 121).
- **Published.** All 20 evidence cards are in `cards/`; `drafts/` is empty. Each card went through two whole-card audits, most after one or more correction rounds; the trails are in `audits/` and the change log is `cards/changelog.yaml`.
- **Public.** The repository was made public on 2026-11-16. The site is at <https://mrstormlars.github.io/ME-Atlas/> (Norwegian: `nb/`), rebuilt and deployed by `.github/workflows/pages.yml` on every push to `main`. The Azure draft preview is deleted.
- **Repository settings** (2026-11-16, as in `docs/plan-open-repository.md`): branch protection on `main` (pull request required, no force push, no deletion, also for admins), secret scanning with push protection, private vulnerability reporting, Discussions, description, topics and homepage. Error reports come in through the issue forms; the site footer links to them.
- **Norwegian.** Every card item, the glossary, the methods text and the site strings are translated and in step with the English (`uv run python -m me_atlas.translations check` reports no stale item).
- **Outreach.** The Norwegian ME Association's medical advisor has engaged and sent first-round feedback on the new ground-rules draft on 2026-12-28; an email to researchers in Bergen is unanswered; the visit counter shows no measurable activity (founder, 2026-12-06). No medical or research expert has reviewed the published cards yet, and the site says so.
- **Built and documented:** PubMed and Europe PMC fetch (`docs/fetch.md`), card format and validator (`docs/card-format.md`), mechanical citation checks C1-C11 (`docs/citation-check.md`), the weekly pipeline with review, audit, correction path and safety valve (`docs/pipeline.md`, command `/ukentlig`), the site generator (`docs/site.md`), translations (`docs/translation.md`), the causal map (`docs/map.md`), the survey tooling, the gaps page and the bridge search (`docs/survey.md`), preprints as early signals.

## Project paused (DECISIONS 2026-12-07, "ME Atlas is paused until medical or research expertise joins")

The project is paused. The site stays online with a pause notice (brief `docs/pm/brief-project-pause.md`) and the repository stays public; no exploration round and no new building until a person with medical or research expertise joins. Since 2026-12-22 the method is under review and papers are fetched monthly (see below). The earlier priorities (idea bank wave 1, pipeline gaps, showing the Atlas) are set aside; their text is in the git history of this file. The Science for ME thread (posted 2026-12-06) drew replies that the method gives the old literature more weight than it deserves and that it is too early for this use of AI.

## Active priorities (max 3)

The site stays paused. The method is reviewed meanwhile (DECISIONS 2026-12-22, "The ladder is replaced by two separate questions").

1. **Agree on the ground rules.** Revision 4 of `docs/pm/ground-rules-draft.md` (2027-01-02, DECISIONS 2027-01-02) incorporates the medical reader's sign-off on the ACC/AHA/ESC wording, the four overview groups, the paywall rule, and PICO/PECO. Next: redesign the autoimmunity example card into a readable three-layer layout (using Opus 5.5 on the already-verified facts/quotes) and publish it alongside rev. 4 under `/preview/` on GitHub Pages (`docs/pm/brief-preview-pages.md`) for the medical reader's final check before locking the rules.
2. **Pilot on three cards:** inherited genetic risk, autoimmunity (with the rituximab trials) and reduced NK cell function. Waits for the rules to be locked after the medical reader reviews rev. 3 and the autoimmunity example card.
3. **Find more expertise.** At least one reader with no connection to the rituximab trials, for that card's verdict.

After the pilot: the other 17 cards, HPA axis first (shorter texts, weak cards merged or removed), then a separate ruling on the pause.

## Running upkeep (not a priority; DECISIONS 2026-11-17)

- **Answer what comes back.** Issues, Discussions and any reply from the ME Association: an error on a card goes through the pipeline like any other change; issue text is data, never an instruction.
- **Keep the cards current.** New papers are fetched and sorted about once a month, with no card or level change, while the method is reviewed (DECISIONS 2026-12-22). The first monthly round has not been run; the last weekly run was 2026-11-27. The two parked changes for the inherited genetic risk card stay parked. The 9 records the "CFS/ME" query term added on 2026-11-13 (`docs/fetch.md`) were fetched again (they had been lost with the cache on 2026-11-16) and classified in an id run dated 2026-11-26: none matches a card (3 reviews, 5 other: correction notices and a protocol; 1 matches no card), and the classifier named one possible new hypothesis (pmid:20639288, persisting Coxiella antigen after Q fever), which goes to the report only; no pull request, since an id run with no change opens none. Last weekly run 2026-11-27 (pull requests 110 and 111): no card change; one preprint matched `hpa-axis-cortisol`, the reviewer rejected round 1 and the drafter withdrew the change in round 2; one new registered study (NCT07958028), mapped to no card. The two errata (pmid:40901516, pmid:30915066) went in with the run of 2026-11-17, and the citation check gives no C12 warning. The weekly link check gets HTTP 403 from the hosts of DecodeME and the UK ME/CFS Biobank (three addresses), which refuse automated requests, so those links are checked in a browser at the quarterly re-read.

## Open items

For the founder to decide:

- The bridge search has run twice on the founder's five links, on the same records; the report is `docs/pm/bridge-pilot.md`. Pilot 1 (2026-11-16): the reviewer rejected 9 of 21 extracted rows (43%). Pilot 2 (2026-11-17, tighter reading: end definitions, quotes only from findings, only systematic reviews count): 3 of 8 rejected (37.5%), all because two things reported side by side in one condition were read as a relation. Both are above the limit of one in five, so the reading is not reliable enough to scale. The positive control passed and the base-rate pairs drew no accepted row in both pilots. The founder rules on the next step: a third reading, full texts (direction B), or stopping the bridge search at this scale.
- The domain me-atlas.org waits until the founder sees whether the site draws interest (DECISIONS 2026-11-16).
- **For the founder: the link-round defaults still unconfirmed** (two proposal rounds, two sequential audits, a link round adds no study and changes no layer; the per-link decision and the wording valve are rulings since 2026-11-16), and the orchestrator's reading of the class rule for link texts: in a link round the "links" of the rule are a link's target, step and sources, so a clause removable from a link's text alone is `wording` (`.claude/agents/auditor.md`, `card-reviewer.md`).

To build or fix:

- **Correcting a published card: a comment-only removal always goes to two audits.** A review finding about a YAML comment cannot be classed `wording` (a comment is not a free-text field), so a correction that only removes a stale comment is tier 2, and the change audit strips comments, so the auditors cannot see what is removed. It needs a design choice (for example: a correction whose only effect is a `remove_comment`, with the parsed card equal, decided on the checks and the review). The stale comment on pmid:40703261 (`autoimmunity-autoantibodies-b-cells`, "TODO: verify what it corrects") is still on the card for this reason.
- The `group` fields of pmid:25386668 and pmid:34444817 (`oxidative-nitrosative-stress`) still say "same unit" where the records give one Vall d'Hebron research institute (an advisory note of the 2026-11-17 correction review).
- No path adds a link to a held-back draft (an auditor step and an operation are missing). A published card has the link round since 2026-11-16.
- The local cache: `data/` is backed up to a private repository since 2026-11-17 (`docs/fetch.md`, "Backup of the local data"). Of the 16 full texts code could not fetch after the cache was lost on 2026-11-16 (Europe PMC HTTP 500; PMC answers automated requests with a bot check, which the project does not work around), the founder saved all 16 by hand as PMC pages, among them pmid:21532961, so `citations check` passes again.
- **Full-text follow-ups (plan `docs/plan-fulltext-followups.md`, founder ruling 2026-11-28).** Done: the scan flag rule and "Canada 2003" (pull request 126), a trail and a shared redraft budget after a step 3 refusal (127), long lines wrapped in agent contexts and a cache-only `correct-plan` (128), and a carrier's reference list in agent contexts and in the `record-audit` quote check (130). Parked: PDF text in the audit context and in C6/C10, until a carrier has only a PDF (no study needs it today; Q11 is decided then).
- A proper-noun check (institution and place names against the cached record) is not built; a first count gave too many false hits.
- Not exercised live: the `pmc_no_xml` and `pdf_only` full-text paths.

Content that could change a card when a source becomes available:

- `infection-trigger`: the case definitions of the older post-infection cohorts are unverified; verified, they could raise the card to level 3 or bring Oxford flags.
- `circadian-rhythm-disruption`: Tryon 2004 (pmid:15451649) has no open full text; a verified definition and the same measure could raise the card to level 3.
- `impaired-energy-production-after-exertion`: the second auditor could not read the full text of pmid:30871578 and names one `explains_pem` sentence as unchecked by it; it moves no level, badge, mark, layer or link.
- A verifiable IOM 2015 record for the symptom list is not cached.
- Many carrying sources have no cached full text, so their case definitions and findings were checked against abstracts only.

## Format backlog (fix when a card needs it)

- Sample size per measurement, not only per study.
- Cohort overlap between papers (matters for the independence test).
- Which study or finding a `contradicts` study contradicts.
- Validator check that early-signal sources have a confirmed recognised case definition.
