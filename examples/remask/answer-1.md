I wrote the full experimental plan to `experiment_plan.md`, built by following the ExperimentAtlas SKILL.md. The headline risk is the 42.1 baseline: that is unusually low for OpenWebText MDLM at 64 steps. Published runs with FP64 sampling report about 100+, and the PGM paper (ICLR 2026) gives 122.9 at 128 steps. FP32 sampling noise is known to lower entropy, and generative perplexity with it, so re-run both arms in FP64 first.

**Coverage caveat.** The atlas has 697 experiments, but only one paper is on MDLMs: PGM, ICLR 2026, which sets the standard reporting: generative perplexity plus entropy across step counts, scored with FP64 logits. No atlas paper tests a re-masking sampler. So the designs and controls below come from adjacent papers, and the baselines come from the MDLM literature.

## Fix these before running anything
1. **How unmasked tokens get scored.** In standard MDLM, the model's output at an already-unmasked position just copies that token back, so it gives no confidence signal. If ReMask needs an extra forward pass to score committed tokens, "same NFE" is false. Report NFE and wall-clock time. (The atlas critique of Temporal SR, ICML 2026, is this kind of hidden extra compute.)
2. **Equal NFE has to mean equal unmasking work.** Re-masking k tokens means more must be unmasked per step to finish in the same number of steps. Log tokens committed per step for both arms.
3. **The FP64 re-run above.** If your gain shrinks under FP64 sampling, a reviewer will reject the main result.

## Experiments, ordered by how much each changes a reviewer's mind per GPU-hour

**E1. Matched-NFE frontier against strong samplers (claim: lower perplexity at equal NFE without losing entropy).**
- **Design:** compare whole curves at equal compute, as in PGM (ICLR 2026) and the MoE-vs-dense paper (ICLR 2026), which adds a tuned baseline and a 2×-compute reference.
- **Varied:** sampler, NFE from 16 to 1024, and a temperature/nucleus sweep for every arm.
- **Baselines:**
  - MDLM ancestral sampling, with and without nucleus
  - **ReMDM** (all variants); this is the closest prior work and the one a reviewer will name first
  - P2-style path planning
  - predictor-corrector sampling
  - the baseline at 2× and 4× NFE
- **Metrics:** generative perplexity under two scorers (GPT-2 Large and Llama-3-8B), unigram entropy, MAUVE, distinct-n.
- **Statistics:** 5 seeds × 1024 samples, 95% bootstrap confidence intervals. The headline number is perplexity at matched entropy, not at one temperature.
- **Proves you wrong:** ReMDM or a tuned-temperature baseline touches the ReMask curve at equal NFE, or the gap disappears at matched entropy.

**E2. Lowest-confidence vs random re-masking (claim: the choice of tokens matters).**
- **Design:** same budget, chosen vs random, as in CoPE (ICML 2026). Use paired sign-flip and bootstrap tests, as in DecodeShare (ICML 2026).
- **Arms, all with the same k_t schedule:** lowest-confidence, random, highest-confidence, no re-masking.
- **Proves you wrong:** random re-masking recovers 80% or more of the gain. Then the effect is ReMDM-style resampling, not self-correction.

**E3. Code infilling (claim: pass@1 31% → 44%).**
- **Benchmarks:** HumanEval-Infilling (single-line, multi-line, random-span) plus a second benchmark chosen before seeing results.
- **Model and arms:** a code MDLM (DiffuCoder, Dream-Coder or LLaDA). Run the baseline at equal NFE and at 2× NFE, ReMDM, random re-masking, and ReMask.
- **Metrics:** pass@1 and pass@10 from 10 samples per problem, a per-problem paired test, 3 seeds.
- **Tuning:** tune ReMask on an MBPP-derived validation split, never on HumanEval.
- **Proves you wrong:** the gain is not significant under the paired test, or the baseline at 2× NFE does at least as well.

**E4. Early-commit attribution (claim: most of the gain comes from tokens committed in the first 20% of steps).**
- **Design:** group tokens by when they were committed (first 20%, 20–60%, last 40% of steps). Allow re-masking only within one group, holding the total number of re-masks equal across arms, plus a random control within each group.
- **Why the budget must match:** early tokens are eligible for longer, so without matching "early" wins trivially.
- **Proves you wrong:** early-only recovers less than 50% of the gain, or late-only does about as well.

**E5. Does ReMask actually fix errors? (mechanism)**
- **(a) Natural text:** for re-masked tokens, compare log-probability under a strong autoregressive judge before and after. Report the share of changes that improve it, against random re-masking.
- **(b) Planted errors:** overwrite tokens at 10% of the way through sampling, at known positions. Measure how often they get re-masked and repaired. This is the most direct test of the "undo mistakes" claim.
- **Proves you wrong:** confidence ranks planted errors no better than chance (AUROC ≈ 0.5).

**E6. Sensitivity.** Sweep k₀ from 0 to 16% of length against four schedules, and report the whole curve. It counts against you if the gain appears only for a narrow range of k₀.

**E7. Overhead and a second backbone.** Measure wall-clock time and memory, then repeat the main comparison on LLaDA-8B or Dream-7B on GSM8K.

## Rigour gaps
Most checks are covered: matched tuning, random controls, a 2×-NFE reference, the planted-error test, seeds, paired tests, and tuning kept off the test sets. Two gaps remain:
- **No human evaluation.** Generative perplexity can be gamed, and it carries C1. A 200-pair blind preference study of ReMask vs ReMDM at equal NFE would close this cheaply.
- **The ReMDM and P2 baselines must be run from their own code with equal tuning.** Otherwise E1 has no force.

## Cost
At 170M parameters, E1, E2 and E4–E6 together should take roughly 10–15 H200-hours. E3 and E7 on a 7–8B model need a few hours per arm. All of it fits in 24-hour `scavenger-h200` jobs, so none of the prepaid `h200-hp` budget is needed.