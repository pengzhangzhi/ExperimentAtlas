# ReMask — experimental plan (built with ExperimentAtlas)

## 0. Claims, types, falsifiers

| # | Claim (one sentence) | Atlas claim type | Falsifier |
|---|---|---|---|
| C1 | At equal NFE, ReMask gives lower Gen-PPL than standard MDLM sampling **without lowering entropy** (OWT, 64 steps: 42.1 → 27.8). | efficiency + comparative-performance | At matched NFE **and matched entropy** (temperature/nucleus tuned for every arm), the Gen-PPL gap is inside the 95% CI. Or the strongest existing remasking sampler (ReMDM, P2-style, PC corrector) at the same NFE comes within the CI of ReMask. |
| C2 | The gain carries over to a task with ground truth: code-infilling pass@1 31% → 44%. | generalization | Paired per-problem test shows no significant gain at matched NFE. Or the baseline at **2× NFE** already beats ReMask, so ReMask is no better than spending the compute on more steps. |
| C3 | The gain comes from re-masking **low-confidence** tokens, not from re-masking as such. | attribution | Random re-masking with the same k_t schedule recovers ≥ ~80% of the gain. |
| C4 | Most of the gain comes from correcting tokens committed in the first 20% of steps. | attribution (+ mechanism) | With the total re-mask budget held equal, restricting eligibility to early-committed tokens recovers < 50% of the gain, or restricting it to late-committed tokens recovers about as much. |
| C5 | (Implied mechanism) Re-masked tokens are actually *errors*, and re-prediction *fixes* them. | mechanism | Changed tokens are not more likely to be wrong than unchanged ones (judged by a strong AR model / ground truth), or changes do not improve them more often than chance. |

## 1. Atlas exemplars used

- **PGM vs MDLM**, ICLR 2026 (iclr26-4942, https://arxiv.org/abs/2505.18883): e1 shows the standard MDLM OWT protocol: Gen-PPL **and unigram entropy** across 32–1024 steps, GPT-2 Large judge, **logits cast to FP64**. e4 shows that the quality ranking flips between ancestral and nucleus sampling. The atlas confounders for it: single run, one baseline family.
- **MoE vs dense under equal resources**, ICLR 2026 (iclr26-4363/e3, https://arxiv.org/abs/2506.12119): compares at equal compute against a *tuned* baseline and adds a **2×-compute baseline** as a reference.
- **RefineStat**, ICLR 2026 (iclr26-2454/e2, https://arxiv.org/abs/2509.01082): budget-matched against **best-of-N** of the baseline at equal tokens, 5 repeats.
- **RSBI**, NeurIPS 2026 (neurips26-3077/e4, https://arxiv.org/abs/2611.12422): re-plots quality against *cost-charged* budget when one arm's operations cost more. Relevant if ReMask's scoring is not free.
- **CoPE**, ICML 2026 (icml26-5810/e3, https://arxiv.org/abs/2503.21227): selected vs **random** vs exhaustive placement at the same budget.
- **DecodeShare**, ICML 2026 (icml26-5933/e3, https://arxiv.org/abs/2607.20469): size-matched random controls with **paired bootstrap CIs and sign-flip tests**. This is the strongest attribution control in the atlas.
- **Reward-tail search**, NeurIPS 2026 (neurips26-4879/e2, https://arxiv.org/abs/2602.01485): quality-vs-budget curves over the full budget range. The atlas critique is "only BoN baseline, no seeds", which is exactly the criticism to pre-empt.
- **Temporal SR**, ICML 2026 (icml26-0872/e2, https://arxiv.org/abs/2508.06026): the atlas confounder there is that counting iterations hid extra hidden compute. The same risk applies to "equal NFE" here.

Coverage caveat: the atlas holds 697 experiments, and **only one paper (PGM) is on MDLMs**. No atlas paper tests a remasking sampler. The design patterns come from adjacent fields, and the baselines below come from the MDLM literature, not from the atlas.

## 2. Pre-flight checks (do these before any experiment; they cost minutes)

1. **The posterior at unmasked positions.** Under MDLM's SUBS parameterisation, logits at unmasked positions are carried over and say nothing. State exactly how ReMask scores committed tokens:
   (a) confidence stored at commit time,
   (b) logits at unmasked positions from a model whose output there means something, or
   (c) an extra pass with the token masked.
   For (c), "equal NFE" is false unless those passes are counted. Report NFE **and** wall-clock (RSBI pattern).
2. **Equal NFE has to mean equal *unmasking work*.** If you re-mask k_t tokens, the sampler must unmask more per step to finish in T steps. Log the number of tokens committed per step for both arms.
3. **The baseline Gen-PPL of 42.1 at 64 steps is suspiciously low** for OWT MDLM. Published FP64 numbers are around 100+ at 64–128 steps; PGM reports 122.9 at 128 steps. FP32 Gumbel sampling is known to lower entropy and with it Gen-PPL. Re-run **both arms with FP64 Gumbel/categorical sampling** and report unigram entropy for every number. If ReMask's gain shrinks under FP64, that alone would sink the paper with a reviewer.

## 3. Experiments, ordered by how much each changes a reviewer's mind per GPU-hour

### E1. Matched-NFE quality–diversity frontier against the strongest samplers (C1) — *main table and figure*
- **Pattern:** budget-matched-comparison + quality-cost-frontier (iclr26-4942/e1, iclr26-4363/e3, neurips26-4879/e2).
- **Varied:** sampler × NFE ∈ {16, 32, 64, 128, 256, 1024} × temperature/nucleus p (sweep at least 5 values per sampler, so each method traces a Gen-PPL-vs-entropy curve).
- **Held fixed:** same checkpoint (MDLM-OWT 170M; add a second, e.g. the SEDD/MDLM checkpoint or a larger one), sequence length 1024, FP64 sampling, the same Gen-PPL evaluator, the same number of samples, and equal NFE (and report wall-clock).
- **Baselines (each tuned on the same grid):**
  1. MDLM ancestral, and with nucleus / top-k
  2. confidence-ordered unmasking with no re-masking
  3. **ReMDM** (Wang et al. 2025; -cap, -rescale, -conf variants), the closest prior work and the one a reviewer will name first
  4. P2 / path-planning style re-masking (Peng et al. 2025)
  5. predictor-corrector / DFM corrector sampling at equal NFE
  6. the baseline at 2× and 4× NFE, as a reference for how much compute ReMask is "worth"
- **Metrics:**
  - Gen-PPL under **two** evaluators (GPT-2 Large and a modern LM such as Llama-3-8B) so that evaluator-specific gaming is visible
  - unigram entropy
  - MAUVE against held-out OWT
  - repetition rate (distinct-n)
- **Statistic:** 5 sampling seeds × 1024 samples. Report mean ± 95% bootstrap CI over samples. The headline comparison is **Gen-PPL at matched entropy**, read off the frontier by interpolation, not at a single temperature.
- **Expected if true:** the ReMask frontier lies strictly below every baseline frontier at 32–128 NFE, with the gap narrowing at 1024 NFE.
- **Falsifier:** ReMDM or the tuned-temperature baseline crosses or touches the ReMask frontier at matched NFE, or the gain disappears at matched entropy.

### E2. Selection rule vs random re-masking (C3)
- **Pattern:** component-substitution with random-control (icml26-5810/e3, icml26-5933/e3).
- **Arms, all with the identical k_t schedule and NFE:** lowest-confidence (ReMask), **uniform random**, highest-confidence (anti-control), oldest-first, and no re-masking.
- **Metrics:** Gen-PPL at matched entropy and code pass@1. Use paired tests on the same seeds/prompts (sign-flip or paired bootstrap).
- **Falsifier:** random reaches ≥ 80% of the ReMask gain. If so, the effect is "noise injection / resampling" (the ReMDM story), not "self-correction".

### E3. Code infilling with ground truth (C2)
- **Pattern:** multi-benchmark head-to-head with a paired test.
- **Setup:**
  - a code-capable MDLM (e.g. DiffuCoder / Dream-Coder / LLaDA)
  - **HumanEval-Infilling (single-line, multi-line, random-span)** plus a second benchmark (SantaCoder-FIM or CRUXEval-style infill) chosen *before* seeing results
- **Arms:** baseline at equal NFE, baseline at 2× NFE, ReMDM, random re-masking, ReMask.
- **Metric:** pass@1 estimated from n = 10 samples per problem (unbiased estimator), plus pass@10.
- **Statistic:** per-problem paired bootstrap / McNemar, 3 seeds.
- **Hyperparameters:** tune k_0 and the schedule on a held-out validation split, e.g. MBPP-derived infilling. Never tune on HumanEval.
- **Falsifier:** the gain is not significant under the paired test, or baseline at 2× NFE ≥ ReMask.

### E4. Early-commit attribution at a matched budget (C4)
- **Pattern:** stratified-breakdown + confound-isolating-control.
- **Design:** bin committed tokens by commit time: first 20%, 20–60%, last 40% of steps. Run ReMask with eligibility restricted to each bin, with the **total number of re-mask operations held equal** across arms. Also run a random-within-bin control.
- **Why the budget must be matched:** early tokens are eligible for re-masking for longer. Without matching, "early" wins trivially.
- **Also report:** where the changed tokens come from, i.e. the fraction of *changed* tokens by commit-time bin.
- **Falsifier:** early-only recovers < 50% of the full gain, or late-only ≈ early-only.

### E5. Do re-masks fix errors? (C5)
- **Pattern:** targeted-quantity-check + planted-ground-truth-recovery.
- **(a) Natural text:** for each re-masked token, compare its log-prob under a strong AR judge before and after re-prediction. Report:
  - the % of re-masks that change the token
  - the % of changes that improve the judge log-prob, against the same numbers for random re-masks
- **(b) Planted errors:** at step 0.1T, overwrite m committed tokens with random tokens (known positions). Measure the detection rate (are they re-masked?) and the recovery rate, against the baseline, which cannot recover. This is the cleanest evidence for the "undo mistakes" story.
- **(c) Optional ground-truth task:** Sudoku / constraint satisfaction, where errors are checkable.
- **Falsifier:** confidence does not rank planted errors above chance (AUROC ≈ 0.5), or changed tokens do not improve more often than random changes.

### E6. Schedule and budget sensitivity
- **Pattern:** hyperparameter-sensitivity-sweep.
- **Sweep:** k_0 ∈ {0, 1, 2, 4, 8, 16}% of length × schedule (linear decay, constant, cosine, re-mask only in the first half).
- **Report** the curve, not the best point. Choose the default on the validation split.
- **Falsifier:** the gain exists only in a narrow band of k_0.

### E7. Overhead profiling and a second backbone (cheap, but reviewers ask for it)
- Wall-clock and memory per sample at batch size 1 and 32, with warm-up, mean ± std over 20 batches (as in iclr26-4942/e7).
- The E1 main row repeated on a larger MDLM (LLaDA-8B / Dream-7B) on GSM8K or MATH500 to show the method carries over across backbones.

## 4. Rigour checklist

| Check | Status |
|---|---|
| Matched compute | NFE matched by design. Wall-clock and the scoring pass must be audited (pre-flight 1–2). |
| Matched tuning | Every sampler gets the same temperature/p grid and its own best hyperparameters, selected on validation. |
| Random control | E2 and E4 (random-within-bin). |
| Oracle / trivial bounds | Baseline at 2–4× NFE (upper reference). Planted-error oracle in E5b. |
| Seeds and significance | ≥ 3–5 sampling seeds, bootstrap CIs, paired tests. |
| Held-out test | HumanEval used only for the final run. Tune on an MBPP/OWT-validation split. |
| Metric validity | Gen-PPL is gameable, so pair it with entropy, MAUVE and a second evaluator. **Cannot fully satisfy:** no human-preference study is planned. A 200-pair blind human or LLM-judge preference study (ReMask vs ReMDM at equal NFE) would close this gap at low cost. |

## 5. Cost sketch (MDLM-170M and one 7–8B model)
- E1: about 6 NFE × 6 samplers × 5 temperatures × 5 seeds × 1024 samples. A 170M MDLM at L=1024 is roughly 1–3 GPU-hours in total on an H200, plus Gen-PPL scoring.
- E2–E6 are small reruns of the same harness, under 10 GPU-hours combined.
- E3/E7 on a 7–8B model: about 164 problems × 10 samples × 5 arms × 3 seeds, a few H200-hours each.
- Everything fits in 24 h jobs on `scavenger-h200`. None of this needs the prepaid `h200-hp` budget.
