# Brief: put the site on pause

From the project manager to `/orchestrator`, 2026-12-07. Ruling: `docs/pm/DECISIONS.md` 2026-12-07, "ME Atlas is paused until medical or research expertise joins".

## Why

The founder has paused ME Atlas until someone with medical or research expertise joins. The first expert reading (a professor of medicine on Science for ME, 2026-12-06) said that the ladder gives the old literature more weight than it deserves: it counts findings that are reported and repeated, not findings that survive critique, and it places inherited genetic risk, the one finding he called solid, below six other hypotheses. The site stays online, but it must no longer read as a current, graded map.

## Done

1. **Front page is a pause notice** (English and Norwegian). In plain words and short, it says:
   - what the project set out to do: one place that shows how far the evidence for each proposed cause of ME/CFS has come, for patients, carers and researchers;
   - that it is paused, since 7 December 2026, and why: no medical or research expert has reviewed it, and its grading counts findings that are reported and repeated rather than findings that hold up under critique, so it can give weak findings too much weight;
   - that the founder would like to work with someone with medical or research expertise in ME/CFS to do it properly, and how to get in touch: through the repository's GitHub Discussions (or an issue) and the founder's member name `mrstorm` on Science for ME. No email address and no personal name beyond what the site already shows;
   - that the earlier draft content is kept for reference only, with one link to it (for example "View the paused draft").
   The founder decides the final wording in the pull request.
2. **The earlier front page** (the ladder overview) stays reachable at its own address, linked from the pause notice, so that existing links to cards and pages still work.
3. **Every other page** (cards, causal map, "What is missing", methods, glossary, both languages) shows a short notice at the top: the project is paused, the content has not been reviewed by an expert, is not maintained, and should not be relied on. It links to the pause notice. One template change, not text per card.
4. **No file in `cards/` changes**, and no level, layer, link or translation of card text.
5. **No weekly-run machinery is deleted.** Nothing in the pipeline code changes beyond what the site build needs.
6. Norwegian strings follow `docs/translation.md`; if a review step cannot run, the pull request says so.
7. Tests pass (`uv run pytest`), lint is clean, the site builds; the pause notice and the per-page notice have offline tests; golden fixtures are updated.
8. `README.md` gets a short paragraph at the top that the project is paused, with the same reason, pointing to the pause ruling.
9. Work on a `docs/…` or `fix/…` branch from `origin/main`, open a pull request, do not merge. The evaluator gets this list and the diff.

## Out of scope

- Taking the site down, deleting cards, or changing the repository's visibility (the founder wants the repository public as it is).
- Zenodo: no new release.
- Anything posted on Science for ME.
