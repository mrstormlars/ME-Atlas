# Brief: deep check of the three top kernels, and a simpler exploration plan

Written 2026-12-04 by the project manager for `/orchestrator`. Ruling: `docs/pm/DECISIONS.md` 2026-12-04, "Exploration track: depth before breadth".

## Goal

Find out whether the exploration track produces anything a researcher would want, by checking the three highest-scoring kernels in `explorations/KERNELS.md` (`K-003a`, `K-005a`, `K-003b`) thoroughly enough to show them to an outside reader, and by simplifying `docs/plan-explorations.md` so that it stops rewarding coverage.

## Why

Six leads and ten kernels exist, and nobody able to judge them has seen one. The novelty score is the weakest part: the Devil's Advocate cannot search PubMed, so "never tested in ME/CFS" rests on the drafter's one search. Both top kernels are lookups in DecodeME data and claim Novelty 3; if the cohort's own group has already done or published the analysis, showing the kernel would cost credibility.

## Done

Part 1, deep check (per kernel):

1. A fresh agent that has not seen the lead's drafting rationale searches PubMed and Europe PMC (preprints included) for whether the kernel's test is already done, published or announced in ME/CFS, the publications of the named cohort or resource included. The search terms and the number of hits are recorded.
2. The kernel gets one of: `stands`, `already_known` (with the fetched record), or `weakened` (with the reason). An `already_known` kernel gets no brief, and its row in `KERNELS.md` is marked.
3. Every PMID in the brief is checked mechanically against a fetched record (title and year), not by an agent reading it. Use the existing fetch and citation tooling if it can do this without touching the weekly pipeline's state; if it cannot, say so and stop rather than build new tooling.
4. Each kernel that stands gets a brief of at most one page in `explorations/briefs/`: the question, the test, the data it needs and where the registry says such data exist, what result would refute it, the strongest objection, and the sources. The brief states at the top that it is AI-generated, unreviewed by any expert, and no treatment advice.
5. No availability claim about a resource (for example that a cohort holds a given genotype or sample) goes beyond what `registry/resources.yaml` states.

Part 2, plan revision (`docs/plan-explorations.md`, `explorations/README.md`, `explorations/TEMPLATE.md`, `explorations/KERNELS.md`):

6. Section 5: rounds 3–10 are marked paused, with the reference to the ruling. The stop/go checkpoint is the outside response to the briefs. Lens 3 and Lens 4 may each get one round after it, with no coverage requirement.
7. Section 6: the matrix is described as a record of what was covered. The sentences that make filling it a goal ("20/20 cards covered", "systematic matrix completion") are removed.
8. A lead keeps to the template's stated length; the runbook says so and gives a limit.
9. A kernel with Plausibility 1 is listed in a separate "parked" table in `KERNELS.md` and is not ranked. Existing rows are moved, not rewritten.
10. The Devil's Advocate step gains the independent "already tested?" search from clause 1 for any kernel it scores Novelty 3.

Boundary:

11. No change to `cards/`, `drafts/`, `src/`, `tests/`, `content/`, `translations/`, the site or the weekly pipeline's cache.

## Out of scope

- New leads, rounds 3–10, any new lens.
- Sending anything to anyone: the founder chooses whether and to whom the briefs are shown.
- New Python tooling or permanent subagent definitions.
- Moving `explorations/` out of the public repository. Report only whether a Zenodo release archives it (see `.zenodo.json` and the release workflow), so the founder can decide.

## To report back

- The status of each of the three kernels and the record behind any `already_known`.
- Whether the mechanical PMID check could be done with existing tooling.
- The Zenodo answer.
