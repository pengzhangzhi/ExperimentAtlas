<h1 align="center">ExperimentAtlas</h1>

<p align="center">
  <b>How accepted ICLR, ICML and NeurIPS 2026 papers test their claims, one experiment at a time.</b><br>
  Give Claude Code or Codex your claim and get an experimental plan modeled on experiments that convinced reviewers: designs, baselines, controls, metrics, and the result that would prove you wrong.
</p>

<p align="center">
  <a href="https://pengzhangzhi.github.io/ExperimentAtlas/"><img alt="Browse" src="https://img.shields.io/badge/browse-ExperimentAtlas-1a1b1a"></a>
  <a href="SKILL.md"><img alt="Agent skill" src="https://img.shields.io/badge/agent-SKILL.md-1a1b1a"></a>
  <a href="references/taxonomy.md"><img alt="Taxonomy" src="https://img.shields.io/badge/taxonomy-references-ffe45c"></a>
</p>

<p align="center">
  <a href="https://pengzhangzhi.github.io/ExperimentAtlas/"><img src="assets/site.png" alt="The ExperimentAtlas website: experiments filed by design pattern, with what they vary, measure and control" width="900"></a>
</p>

**Preview release.** The atlas currently covers 100 papers (697 experiments), a mixed sample across ICLR, ICML and NeurIPS 2026 used to build and validate the taxonomy. The full corpus (about 17,500 papers, the same as Fig1 Atlas) is next.

## Plan your experiments

Open Claude Code or Codex next to your draft or code, and paste this:

```text
I need experiments that would convince a reviewer of my claim.
My claim and setting: <your claim, method and setup, or a path to your draft>

Use ExperimentAtlas: clone https://github.com/pengzhangzhi/ExperimentAtlas and follow its SKILL.md.
Find accepted papers that tested the same kind of claim, then give me a concrete experimental plan: designs, baselines,
controls, metrics, and the result that would prove me wrong.
```

The agent then:

1. **Pins down your claim**: what kind of claim it is, and the result that would falsify it.
2. **Finds experiments in accepted papers** that tested the same kind of claim, in any field, and the controls they held fixed.
3. **Writes the plan**: design, baselines, what is held fixed, metrics, seeds, expected result and falsifier for each experiment.
4. **Checks it for rigour**: matched compute and tuning, ablations with random controls, held-out data, enough seeds.

It aims to test your claim, not to find experiments that flatter it.

## Example: an experimental plan for one claim

A recorded Claude Code run. The draft is a made-up test paper (the same one used in the [Fig1 Atlas example](https://github.com/pengzhangzhi/Fig1-Atlas#example-a-draft-becomes-a-figure-in-two-messages)), so its numbers are not real results.

**You give it** [the draft](examples/remask/draft.md) and the claim: a training-free sampler beats the baseline at the same number of network evaluations.

**You get back** in about two and a half minutes [an ordered experimental plan](examples/remask/experiment_plan.md). It starts with what to fix before running anything:

> The headline risk is the 42.1 baseline: that is unusually low for OpenWebText MDLM at 64 steps. Published runs with FP64 sampling report about 100+ ... FP32 sampling noise is known to lower entropy, and generative perplexity with it, so re-run both arms in FP64 first.

Then seven experiments, each with a design borrowed from an accepted paper (a matched-NFE frontier against the strongest samplers; the selection rule against random re-masking at the same budget, borrowed from size-matched random controls; an attribution of the gain to early-committed tokens; planted errors to test whether re-masks find them), the baselines a reviewer will ask for, what is held fixed, seeds and statistics, and the result that would refute the claim. For example: if random re-masking reaches 80% of the gain, the effect is resampling noise, not self-correction. The agent also says where the atlas has no close example and the design is its own.

## Design patterns

Every experiment is filed by its **design pattern**, a reusable design you can copy. The patterns were induced from the experiments and grounded in the methodology literature ([report](docs/research.md)).

| Family | Patterns | Experiments |
|---|---|---:|
| Comparative evaluation against alternatives | Multi-benchmark head-to-head table, Budget- or capacity-matched comparison, Quality-versus-cost frontier sweep, Many-model benchmark leaderboard, Human preference or side-by-side qualitative comparison | 203 |
| Component attribution | Leave-one-out component ablation, Cumulative build-up ablation, Component substitution / design-choice swap, Confound-isolating control | 157 |
| Robustness and sensitivity | Hyperparameter sensitivity sweep, Input perturbation / corruption stress test, Evaluator, seed and infrastructure stability | 69 |
| Generalization and transfer | Cross-dataset / cross-domain replication, Cross-backbone / cross-architecture transfer, Train-on-one, test-on-unseen split, Module transplant into another system or task | 60 |
| Scaling and extrapolation | Scale sweep for trend or optimum, Fit early, predict later, Resource cost vs problem size profiling | 54 |
| Synthetic settings and theory validation | Simulation vs theoretical prediction overlay, Constructed toy counterexample, Planted ground-truth recovery | 24 |
| Mechanistic / internal analysis | Probing and representation similarity, Causal intervention on internals with matched controls, Visualizing learned internals over training, Verify the method moves its target quantity | 58 |
| Behavioral diagnostics of outputs | Failure-mode categorization, Stratified performance breakdown, Controlled input injection probe, Qualitative case study / post-mortem | 50 |
| Measurement validity and data audits | Metric or judge agreement with human or ground truth, Leakage, contamination and shortcut control, Dataset characterization and audit | 21 |

Each experiment also records the **kind of claim** it tests, the **controls the paper states** (matched compute, matched tuning, random control, seeds, significance, ...), its variables, baselines, datasets and the stated result with a verbatim quote. Marked as the atlas's own: a domain-free design template, the result that would have refuted the claim, and possible confounders. [references/taxonomy.md](references/taxonomy.md) has the details.

## Other ways to use it

**Browse** [pengzhangzhi.github.io/ExperimentAtlas](https://pengzhangzhi.github.io/ExperimentAtlas/): search by meaning or filter by every axis of the taxonomy.

**Install as a Claude Code skill:**

```bash
git clone https://github.com/pengzhangzhi/ExperimentAtlas ~/.claude/skills/experiment-atlas
```

**Search by hand** (standard-library Python; without a clone the scripts read the website's data):

```bash
python3 scripts/search.py --list
python3 scripts/search.py --claim_type efficiency --controls matched-compute,matched-tuning
python3 scripts/search.py --pattern leave-one-out-ablation --q "loss term"
python3 scripts/show.py icml26-2016            # all experiments of one paper
```

**Agents without a shell** can start from [llms.txt](https://pengzhangzhi.github.io/ExperimentAtlas/llms.txt).

## How it was built and how good it is

Experiments are extracted in the same model call as the paper's story (StoryAtlas), so claims link to the experiments that support them. Numbers and conclusions come from the paper; the controls field lists only what the paper states. Stability, quote verification and retrieval quality are in [docs/evaluation.md](docs/evaluation.md). The shared pipeline lives in [Fig1-Atlas/pipeline](https://github.com/pengzhangzhi/Fig1-Atlas/tree/main/pipeline).

## The Atlas family

| | Unit | Use it to |
|---|---|---|
| [Fig1 Atlas](https://github.com/pengzhangzhi/Fig1-Atlas) | a paper's Figure 1 | design your Figure 1 |
| [StoryAtlas](https://github.com/pengzhangzhi/StoryAtlas) | a paper's story | frame your paper |
| [ExperimentAtlas](https://github.com/pengzhangzhi/ExperimentAtlas) | one experiment | plan experiments that test your claim |
| [PlotAtlas](https://github.com/pengzhangzhi/PlotAtlas) | one plot panel | plot your results |

All four are built from the same accepted ICLR, ICML and NeurIPS 2026 papers with the same paper ids, and link to each other.

## Licensing and takedown

Quotes are short, verbatim, attributed, and checked against the paper text. Everything else (labels, templates, critiques) is written by this project, by a language model, and can be wrong. Figures remain © their authors and are hosted only for papers whose arXiv license is CC BY, CC BY-SA, CC0, CC BY-NC or CC BY-NC-SA.
The code and the project-written annotations are under the [MIT license](LICENSE).

**Authors:** to remove an entry, [open an issue](https://github.com/pengzhangzhi/ExperimentAtlas/issues).
