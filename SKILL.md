---
name: experiment-atlas
description: Design experiments that test an ML claim rigorously. Finds experiments in accepted ICLR, ICML and NeurIPS 2026 papers that tested the same kind of claim (efficiency, attribution, generalization, mechanism, scaling, ...), notes the controls they held fixed, and writes a concrete experimental plan with baselines, controls, metrics, seeds and falsification criteria. Use when the user asks what experiments to run, how to validate or ablate a method, how to answer a reviewer, or whether an evaluation is convincing.
---

# ExperimentAtlas: test a claim the way strong papers do

Every experiment in the atlas is annotated with its **design pattern** (a reusable design such as leave-one-out
ablation, budget-matched comparison, constructed counterexample), the **claim type** it tests, the **controls the
paper states** (matched compute, matched tuning, random control, seeds, significance, ...), its variables,
baselines, datasets, the stated result with a verbatim quote, and the atlas's own critique: a domain-free design
template, the result that would have refuted the claim, and possible confounders.

The goal is to test the user's claim, not to collect experiments that flatter it.

All commands run from the repo root with `python3` (standard library only); without a clone they fall back to the website's data.

## Workflow

1. **Pin down the claim.** From the user's draft or description, write each claim as one sentence and label its
   type (`python3 scripts/search.py --list` shows claim types, design patterns and controls with definitions).
   For each claim write its **falsifier**: the result that would show it is wrong.

2. **Search for analogous experiments**, for each claim:
   ```bash
   python3 scripts/search.py --claim_type attribution --limit 20                          # same kind of claim
   python3 scripts/search.py --claim_type efficiency --controls matched-compute,matched-tuning   # rigorous ones
   python3 scripts/search.py --pattern constructed-counterexample --q "optimal policy differs"
   python3 scripts/search.py --q "does the gain come from extra compute"                  # by meaning
   ```

3. **Read 5-10 of them.** `python3 scripts/show.py <paper id>` prints all experiments of a paper; note the
   controls, the number of seeds, how baselines were tuned, and the threats the atlas lists.

4. **Write the plan.** For each experiment:
   - the question and the claim it tests; the design pattern, with 1-2 exemplar experiments (paper, link, id)
   - what is varied, what is held fixed (be explicit about compute, data, parameters and tuning budget)
   - baselines (strongest current ones, run with equal tuning), datasets and metrics, number of seeds, the
     statistic to report (mean ± std or CI, a paired test when comparing)
   - the expected result if the claim holds, and the **falsifier**
   - cost estimate (runs × time) if the user gave their setup
   Order experiments by how much they would change a reviewer's mind per unit of compute.

5. **Check rigour** before handing over:
   - matched compute, parameters, data and tuning across arms for any efficiency or architecture claim
   - ablations remove one thing at a time and include a random or null replacement, not only removal
   - a sanity baseline (trivial or oracle) and a held-out test set untouched by model selection
   - at least 3 seeds for anything with variance; datasets chosen before seeing results
   - automatic metrics or LLM judges validated against humans when they carry the claim
   Say which checks the plan cannot satisfy and why.

## Notes
- Fields marked as the atlas's (design template, falsifier, threats) were written by a model. Results, limitations
  and quotes come from the papers; quotes were checked verbatim.
- "Controls" lists only what the paper states. A missing control may have been done but not reported.
- Related skills: StoryAtlas (framing), PlotAtlas (plotting the results), Fig1 Atlas (Figure 1).
