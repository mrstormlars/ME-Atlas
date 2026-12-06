# Brief: the site stops calling every card a cause

From the project manager to `/orchestrator`, 2026-12-06. Ruling: `docs/pm/DECISIONS.md` 2026-12-06, "The site stops calling every card a proposed cause".

## Problem

The front page says "Causes of ME/CFS: where the evidence stands" (`content/i18n/en.yaml`, `index.h1`) and "Each bar shows how far the evidence for one proposed cause of ME/CFS has come" (`index.lead`). The export title says "evidence cards on the causes of ME/CFS and long COVID" (`src/me_atlas/export.py`, `TITLE`). But 14 of the 20 cards sit in the layer `dysfunction` (spec section on layers: "What goes wrong in the body?"): differences measured in patients, which may be a cause or a consequence of the illness. A reader on Science for ME pointed out that circadian rhythm disruption and reduced blood flow are usually seen as effects, not causes. The cards themselves say so (for example `circadian-rhythm-disruption`, last `level_reason` item); the framing does not.

Rungs 1 to 3 of the ladder show a difference between patients and controls, which cannot tell cause from consequence. That is in the method, but nothing near the bars says it.

## Done

1. Every site-wide heading, lead and title that calls all hypotheses "causes" or "proposed causes" (front page, page titles and meta descriptions, export and Zenodo titles, the shared glossary, `content/` texts) names both kinds: proposed causes and abnormalities found in patients. Suggested wording for the front page: heading "ME/CFS: proposed causes and abnormalities, and where the evidence stands"; the lead adds one plain sentence that most cards describe a difference found in patients, which may be a cause or a consequence of the illness. The founder may change the wording in the pull request.
2. Each card in the `dysfunction` layer shows, on its own page and next to its bar on the front page, a short label in plain words, e.g. "Found in patients: cause or consequence not known". Cards in the other layers are unchanged. The label comes from the card's `layer` field in code, not from hand-written text per card.
3. One sentence near the ladder (front page legend or method page, whichever readers see first) says that rungs 1 to 3 show a difference between patients and controls and do not by themselves show cause.
4. No card file in `cards/` changes; no level, badge, contested mark, layer or link changes. This is site text and presentation only.
5. Norwegian: every changed or new English string has its Norwegian counterpart in `content/i18n/nb.yaml` (and any other translation file it belongs in), following `docs/translation.md`. If the translation step needs review that the session cannot run, the strings are marked as pending in the way that document prescribes, and the pull request says so.
6. A list of every place changed is in the pull request body, and a grep for "cause" in `content/`, `src/me_atlas/` templates and the built site shows no remaining sentence that calls all cards causes.
7. Tests pass (`uv run pytest`), lint is clean, and the site builds. New behaviour (the label for `dysfunction` cards) has an offline test.
8. Work on a `fix/…` branch, open a pull request, do not merge. The evaluator gets this list and the diff.

## Out of scope

- Plain-language summaries on cards (readability): a later `/brainstorm`.
- Changing the rubric, the layers, or which layer a card sits in.
- Anything posted on Science for ME.
