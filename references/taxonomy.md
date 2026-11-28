# Experiment design patterns

Taxonomy version v1. Source: v0 (literature) revised with taxonomy discovery on 401 experiments (discovery_experiment.json).

Counts are over the current 697 experiments. Labels are multi-label where noted; the first label is primary.

## How it changed from the literature-only draft (v0)

- 'manipulation' replaced by data-driven design patterns (9 families, 33 patterns); v0 manipulation labels overlapped (hyperparameter vs scale sweep, ablation vs method swap)
- new 'controls' axis records what is held fixed, which separates rigorous from loose designs
- claim types: efficiency merged; generalization merged; calibration into robustness; new measurement-validity; at most one secondary label

## Design pattern (`pattern`)

Which reusable design is this? Primary first; add a second only if the experiment clearly combines two.

### Comparative evaluation against alternatives

**Multi-benchmark head-to-head table** (`multi-benchmark-head-to-head`, 139). The proposed method and published baselines are run on several standard datasets or metrics and reported in one main table.
  Use if: There are several baselines and several datasets or metrics, and no explicit matching of budget or cost. Not if: Compute, tokens or parameters are explicitly equalised (budget-matched-comparison), or the method is evaluated along a sweep of cost (quality-cost-frontier).
  - [Seeing Through the Brain: New Insights from Decoding Visual Stimuli with fMRI](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0728#e2) (ICLR 2026): Does PRISM outperform existing fMRI-to-image methods on NSD, BOLD5000 and GOD?
  - [Seeing Through the Brain: New Insights from Decoding Visual Stimuli with fMRI](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0728#e3) (ICLR 2026): Are the reconstructions semantically meaningful enough to answer questions about the original image?

**Budget- or capacity-matched comparison** (`budget-matched-comparison`, 13). Methods are compared with compute, tokens, simulator calls, parameters or unique data held equal, so the gain cannot be blamed on extra resources.
  Use if: The design explicitly equalises a resource, or adds a capacity-matched control to rule out 'it is just bigger'. Not if: The resource is swept continuously and a frontier is plotted (quality-cost-frontier).
  - [Reasoning as Representation: Rethinking Visual Reinforcement Learning in Image Quality Assessment](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1185#e11) (ICLR 2026): Can conventional lightweighting of Q-Insight (3B) match RALI?
  - [RefineStat: Efficient Exploration for Probabilistic Program Synthesis](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-2454#e2) (ICLR 2026): Do RefineStat programs have better Bayesian diagnostics and ELPD than the best of several unconstrained samples from the same model?

**Quality-versus-cost frontier sweep** (`quality-cost-frontier`, 18). Methods are traced across a range of budgets, compression rates or step counts to compare whole trade-off curves or Pareto fronts.
  Use if: The x-axis is a resource (bitrate, steps, time, tokens, particles) and every method is plotted along it. Not if: Only the proposed method is swept, to find its own operating point (hyperparameter-sensitivity-sweep).
  - [InfoTok: Adaptive Discrete Video Tokenizer via Information-Theoretic Compression](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1692#e2) (ICLR 2026): How do InfoTok-Flex, InfoTok and ElasticTok compare across a range of compression rates, and does one Flex model match per-rate models?
  - [Overthinking Reduction with Decoupled Rewards and Curriculum Data Scheduling](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-4047#e6) (ICLR 2026): Does DECS keep accuracy under tight limits and not hurt it under loose ones?

**Many-model benchmark leaderboard** (`many-model-leaderboard`, 20). A new benchmark or attack is applied to many existing models in order to characterise the field, not to promote one method.
  Use if: The paper contributes a benchmark, dataset or attack, and the rows are off-the-shelf models. Not if: The rows include a proposed method that is meant to win (multi-benchmark-head-to-head).
  - [CIRBench: Evaluating Large Language Models as LLVM IR Optimizers](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-1366#e1) (ICML 2026): How well can LLMs infer alias, loop, dominator, CFG and basic-property facts from IR?
  - [CIRBench: Evaluating Large Language Models as LLVM IR Optimizers](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-1366#e2) (ICML 2026): Can models fix invalid IR, and how do hints, size and error count matter?

**Human preference or side-by-side qualitative comparison** (`human-and-qualitative-comparison`, 13). Outputs of competing methods are judged by people (pairwise preference, expert ratings) or shown side by side in curated visual comparisons.
  Use if: The evidence is human judgments or curated visual galleries comparing methods. Not if: People are used to validate a metric or a judge rather than to compare methods (measurement-validity).
  - [InfoTok: Adaptive Discrete Video Tokenizer via Information-Theoretic Compression](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1692#e7) (ICLR 2026): How does reconstruction of one video change as compression increases?
  - [Towards the Explainability of Temporal Graph Networks via Memory Backtracking and Topological Attribution](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-5763#e7) (ICML 2026): Do the selected edges highlight task-relevant kinematic chains in pose-based action classification?

### Component attribution

**Leave-one-out component ablation** (`leave-one-out-ablation`, 32). Each module, loss term or reward is removed from the full system in turn, and the drop is measured.
  Use if: The design is 'full method minus X' for one or more X, starting from the full system. Not if: Components are added cumulatively from a base (additive-buildup-ablation), or X is replaced by a specific alternative (component-substitution).
  - [Seeing Through the Brain: New Insights from Decoding Visual Stimuli with fMRI](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0728#e5) (ICLR 2026): What is the contribution of the object-centric diffusion and attribute/relationship search modules?
  - [Reasoning as Representation: Rethinking Visual Reinforcement Learning in Image Quality Assessment](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1185#e7) (ICLR 2026): Which RALI components contribute to scoring performance?

**Cumulative build-up ablation** (`additive-buildup-ablation`, 11). Components or training stages are added one at a time to a baseline, and the increment from each is reported.
  Use if: The table rows build up from a base toward the full method, or add modules onto external baselines. Not if: The design starts from the full system and removes parts (leave-one-out-ablation).
  - [Mastering Sparse CUDA Generation through Pretrained Models and Deep Reinforcement Learning](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-2747#e6) (ICLR 2026): Do RL and the efficiency reward each improve SpMV speed?
  - [Token-to-Token Alignment of Text Embeddings for Semantic Blending](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-4801#e3) (NeurIPS 2026): What does each alignment stage and each embedding-level design choice contribute?

**Component substitution / design-choice swap** (`component-substitution`, 74). A design choice is swapped for named alternatives (latent space, masking rule, selection criterion, objective form), keeping everything else fixed.
  Use if: Each condition replaces one choice with another concrete option, not with nothing. Not if: The swapped part is outside the method (judge, backend, reward model), so the question is robustness (evaluator-and-infrastructure-swap).
  - [Seeing Through the Brain: New Insights from Decoding Visual Stimuli with fMRI](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0728#e4) (ICLR 2026): Does using the LM text space as latent outperform CLIP text and LDM image latent spaces?
  - [The Art of Scaling Reinforcement Learning Compute for LLMs](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1322#e3) (ICLR 2026): Which design choices change the asymptote A and which change efficiency B?

**Confound-isolating control** (`confound-isolating-control`, 40). A control condition separates the claimed cause from a plausible confound: the same data under SFT versus RL, an oracle input, interaction versus static examples, or a matched random subspace.
  Use if: The question is phrased as 'is it X or merely Y?' and one condition removes X while keeping Y. Not if: It is a plain removal with no named rival explanation (leave-one-out-ablation).
  - [Reasoning as Representation: Rethinking Visual Reinforcement Learning in Image Quality Assessment](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1185#e3) (ICLR 2026): Is the image-to-text reasoning learned by RL dataset-specific or generalizable?
  - [Reasoning as Representation: Rethinking Visual Reinforcement Learning in Image Quality Assessment](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1185#e4) (ICLR 2026): Is reasoning needed in RL training for generalization?

### Robustness and sensitivity

**Hyperparameter sensitivity sweep** (`hyperparameter-sensitivity-sweep`, 44). One method's own hyperparameter (β, depth, step size, threshold, K) is swept to show a stable range or an optimum.
  Use if: Only one method's configuration varies along a scalar knob. Not if: The knob is model or data scale and the goal is a trend or law (scaling-and-extrapolation), or competitors are plotted along the knob (quality-cost-frontier).
  - [Seeing Through the Brain: New Insights from Decoding Visual Stimuli with fMRI](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0728#e8) (ICLR 2026): How does the number of modeled objects per image (1, 2, 4) affect reconstruction?
  - [Reasoning as Representation: Rethinking Visual Reinforcement Learning in Image Quality Assessment](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1185#e10) (ICLR 2026): How sensitive is RALI to PCA dimension, number of basis vectors and buckets?

**Input perturbation / corruption stress test** (`input-perturbation-stress-test`, 18). Inputs or side information are corrupted on purpose (noise, JPEG, attacks, label masking, swapped partitions, paraphrased prompts) at graded severity.
  Use if: A controlled degradation is applied to inputs or supervision, and performance retention is measured. Not if: The shift is a different natural dataset or domain (cross-dataset-replication).
  - [Incentivizing Truthfulness and Collaborative Fairness in Bayesian Learning](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-3678#e2) (ICML 2026): Is truthfulness preserved when the validation likelihood assumption A2 (or A3) is violated?
  - [HeMeR: Heterogeneous Memory Reconciliation for Embodied Agents via Structured KV Reuse](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-8602#e7) (NeurIPS 2026): Does HeMeR stay stable when irrelevant admissible-action candidates are added?

**Evaluator, seed and infrastructure stability** (`evaluator-and-infrastructure-swap`, 7). Something outside the method is varied (judge model, reward model, scoring rule, random seed, black-box solver, number of runs) to check that rankings or fits are stable.
  Use if: The varied element is part of the measurement or execution pipeline, not the method. Not if: The varied element is a design choice of the method (component-substitution).
  - [The Art of Scaling Reinforcement Learning Compute for LLMs](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1322#e5) (ICLR 2026): How much do fitted A and B vary across independent runs?
  - [Off-Trajectory Reasoning: Can LLMs Collaborate on Reasoning Trajectories?](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-3769#e8) (ICLR 2026): Does sampling distractors from the evaluated model itself bias recoverability results?

### Generalization and transfer

**Cross-dataset / cross-domain replication** (`cross-dataset-replication`, 30). The main comparison is re-run on another dataset, domain or real-world setting to show the result replicates.
  Use if: The method and baselines stay the same, and the data or domain changes. Not if: The architecture or backbone changes (cross-backbone-transfer), or the model is trained on one split and tested zero-shot on another (held-out-split-extrapolation).
  - [The Art of Scaling Reinforcement Learning Compute for LLMs](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1322#e11) (ICLR 2026): Does the sigmoidal compute-performance relationship hold in joint math+code RL?
  - [RefineStat: Efficient Exploration for Probabilistic Program Synthesis](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-2454#e6) (ICLR 2026): Does RefineStat generalize to a different probabilistic programming backend?

**Cross-backbone / cross-architecture transfer** (`cross-backbone-transfer`, 17). The method is applied unchanged to a different base model, backbone, generator family or system scale.
  Use if: The base model or architecture is swapped while the method stays fixed. Not if: The new setting is a different task family (module-transplant).
  - [The Art of Scaling Reinforcement Learning Compute for LLMs](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1322#e10) (ICLR 2026): Does ScaleRL stay stable and predictable on a 17Bx16 MoE?
  - [InfoTok: Adaptive Discrete Video Tokenizer via Information-Theoretic Compression](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1692#e8) (ICLR 2026): Does InfoTok keep working at other resolutions and aspect ratios?

**Train-on-one, test-on-unseen split** (`held-out-split-extrapolation`, 7). Training is restricted to one source (a dataset, sequence length, opponent set or model type), and evaluation is on held-out conditions.
  Use if: The train and test conditions are explicitly disjoint by design, including length extrapolation. Not if: The method is simply re-run end-to-end on another dataset (cross-dataset-replication).
  - [MaxSketch: Robust Distinct Counting in Streams via Random Projections](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-0180#e2) (NeurIPS 2026): Does a MaxSketch model trained on short sequences extrapolate to much longer sequences with larger counts?
  - [Distribution Transformers: Fast Approximate Bayesian Inference With On-The-Fly Prior Adaptation](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-3973#e7) (ICML 2026): How do DT and ACE degrade when tested on a meta-prior with largely non-overlapping mass compared with training?

**Module transplant into another system or task** (`module-transplant`, 6). One proposed ingredient is inserted into a different model or a different task to show it is a general improvement.
  Use if: A single component, not the whole method, is ported to a foreign host. Not if: The whole method moves to a new backbone (cross-backbone-transfer).
  - [Improving the Diffusability of Motion Tokenizer](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-6088#e7) (NeurIPS 2026): Does CSA also improve diffusion on image latents, in line with Theorem 1?
  - [Exploring Real-Time Super-Resolution: Benchmarking and Fine-Tuning for Streaming Content](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1512#e9) (ICLR 2026): Does replacing the shifted sigmoid with tanh also help SPAN?

### Scaling and extrapolation

**Scale sweep for trend or optimum** (`scale-trend-sweep`, 24). Model size, data amount, generation length, batch size or task count is swept to reveal a trend or a scale-dependent optimum.
  Use if: The sweep is over a size or amount, and the claim is how the outcome changes with it. Not if: A parametric fit is used to predict unseen scales (fit-and-extrapolate).
  - [The Art of Scaling Reinforcement Learning Compute for LLMs](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1322#e7) (ICLR 2026): Does longer generation length raise the asymptote, and is that predictable early?
  - [The Art of Scaling Reinforcement Learning Compute for LLMs](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1322#e8) (ICLR 2026): How does batch size affect the asymptote, and do small-batch advantages reverse with compute?

**Fit early, predict later** (`fit-and-extrapolate`, 1). A functional form is fitted on small or early runs and checked against held-out larger or later runs.
  Use if: A fitted curve is evaluated on scales it was not fitted on. Not if: The curve is only descriptive (scale-trend-sweep).
  - [The Art of Scaling Reinforcement Learning Compute for LLMs](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1322#e1) (ICLR 2026): Does a sigmoid fit on early compute predict validation performance at far larger compute?

**Resource cost vs problem size profiling** (`resource-complexity-profiling`, 29). Runtime, memory or overhead is measured as input size grows, or under deployment engines, to establish efficiency.
  Use if: The outcome is wall-clock, memory or FLOPs rather than quality. Not if: Quality is plotted against cost for several methods (quality-cost-frontier).
  - [Reasoning as Representation: Rethinking Visual Reinforcement Learning in Image Quality Assessment](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1185#e9) (ICLR 2026): How much memory and time does RALI save relative to Q-Insight?
  - [InfoTok: Adaptive Discrete Video Tokenizer via Information-Theoretic Compression](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1692#e3) (ICLR 2026): How many extra network evaluations and how much latency does each adaptive method need for length selection?

### Synthetic settings and theory validation

**Simulation vs theoretical prediction overlay** (`theory-prediction-overlay`, 8). Empirical curves from controlled simulations are overlaid on the predicted rates, bounds or equilibria across parameter sweeps.
  Use if: A theorem's quantitative prediction is plotted against measurements. Not if: The theory is only qualitatively illustrated with a constructed case (constructed-counterexample).
  - [High-dimensional Analysis of Synthetic Data Selection](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-2940#e1) (ICLR 2026): Does the empirical excess risk match the deterministic equivalent and is it insensitive to the mean shift but sensitive to covariance alignment?
  - [Diffusion Transformers with Representation Autoencoders](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0085#e2) (ICLR 2026): Does diffusion model width need to reach the token dimension to fit RAE latents, independent of capacity from depth?

**Constructed toy counterexample** (`constructed-counterexample`, 11). A minimal hand-built environment or graph exhibits a predicted failure or disagreement.
  Use if: A single designed instance proves existence (policies disagree, work blows up, the update fails). Not if: The result is a parametric sweep against a prediction (theory-prediction-overlay).
  - [SoftJAX & SoftTorch: Empowering Automatic Differentiation Libraries with Informative Gradients](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-2860#e1) (ICML 2026): Does applying STE to each factor of a product give zero gradients where STE on the composite does not?
  - [Incentivizing Truthfulness and Collaborative Fairness in Bayesian Learning](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-3678#e4) (ICML 2026): Does a budget-capped reward remain strictly truthful?

**Planted ground-truth recovery** (`planted-ground-truth-recovery`, 5). Known signals (real images among synthetic ones, true inputs among noise, an exact conjugate posterior) are planted, and recovery is scored.
  Use if: Success is measured against a planted target the method does not see. Not if: The ground truth is a theoretical rate rather than a planted object (theory-prediction-overlay).
  - [High-dimensional Analysis of Synthetic Data Selection](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-2940#e5) (ICLR 2026): Can selectors pick out target-distribution images planted in a pool of synthetic images?
  - [Learning Biophysical Models of Large-Scale Multineuronal Data To Enable Precise Neurostimulation](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-0518#e5) (ICML 2026): Does inference work with realistic heterogeneous RGC morphologies?

### Mechanistic / internal analysis

**Probing and representation similarity** (`representation-probing`, 6). Linear probes, CCA or RSA, or classifiers on activations measure what information representations encode or how similar they are.
  Use if: The output is a readout or similarity score computed from frozen activations. Not if: Activations are edited and behaviour is re-measured (causal-internal-intervention).
  - [Seeing Through the Brain: New Insights from Decoding Visual Stimuli with fMRI](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0728#e1) (ICLR 2026): Which representation space (text, vision-language, vision) is most aligned with fMRI signals?
  - [Seeing Through the Brain: New Insights from Decoding Visual Stimuli with fMRI](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0728#e7) (ICLR 2026): Why do spatial keywords align better with fMRI? Which ROIs drive spatial vs functional-attribute tokens?

**Causal intervention on internals with matched controls** (`causal-internal-intervention`, 4). A subspace, head or update component is erased, restored or amplified, and the behavioural effect is compared with matched random controls.
  Use if: Internal states are edited at inference or in the optimiser, and the downstream effect is measured. Not if: Whole modules of the method are removed and the model is retrained (leave-one-out-ablation).
  - [DecodeShare: Tracing the Shared Pathways of LLM Decode-Time Decisions](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-5933#e6) (ICML 2026): Which part of the 32D shared workspace carries the causal effect, and what tokens does it encode?
  - [AMUSE: Anytime Muon with Stable Gradient Evaluation](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-3817#e2) (NeurIPS 2026): Does evaluating gradients closer to the averaged sequence x_t reduce their dominant component before orthogonalization?

**Visualizing learned internals over training** (`internals-visualization`, 19). t-SNE or PCA, attention maps, routing traces or learned weight maps are plotted to show qualitative structure or how it evolves.
  Use if: The evidence is mainly a visualization of internal quantities, without an intervention. Not if: A quantitative probe or a statistical test is the main evidence (representation-probing).
  - [Reasoning as Representation: Rethinking Visual Reinforcement Learning in Image Quality Assessment](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1185#e1) (ICLR 2026): Does RL change what the model relies on when scoring, and is its reasoning text more quality-relevant?
  - [Reasoning as Representation: Rethinking Visual Reinforcement Learning in Image Quality Assessment](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1185#e2) (ICLR 2026): Do two IQA datasets separate more in visual-token space than in reasoning-text space?

**Verify the method moves its target quantity** (`targeted-quantity-check`, 29). The method is checked to change the intermediate quantity its motivation names (gradient variance, redundant tokens, alignment score, smoothness).
  Use if: The outcome is the mediator posited by the method or theory, not the end metric. Not if: The mediator is correlated across many checkpoints without the method being applied (metric-outcome-correlation).
  - [Overthinking Reduction with Decoupled Rewards and Curriculum Data Scheduling](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-4047#e4) (ICLR 2026): Do methods reduce non-NRP (redundant) tokens or cut necessary reasoning?
  - [Overthinking Reduction with Decoupled Rewards and Curriculum Data Scheduling](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-4047#e7) (ICLR 2026): Which kinds of high-entropy tokens does DECS reduce?

### Behavioral diagnostics of outputs

**Failure-mode categorization** (`failure-taxonomy`, 11). Errors or reasoning traces are coded (manually or by an LLM) into a taxonomy, and their frequencies are compared.
  Use if: The output is a distribution over error or behaviour categories. Not if: Performance is broken down by input attributes rather than by error type (stratified-breakdown).
  - [Towards a Universal Causal Reasoner](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-3264#e8) (NeurIPS 2026): Which faithfulness error types does UniCo training reduce?
  - [IndustryCode: A Benchmark for Industry Code Generation](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-7228#e2) (NeurIPS 2026): What are the dominant causes of model failure on industrial code?

**Stratified performance breakdown** (`stratified-breakdown`, 18). The score or gain is split by difficulty, domain, density, stage or a context factor to find where effects concentrate.
  Use if: The same results are re-sliced by an input attribute. Not if: New inputs are constructed to create the strata (controlled-input-injection).
  - [Overthinking Reduction with Decoupled Rewards and Curriculum Data Scheduling](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-4047#e8) (ICLR 2026): Does DECS reduce redundancy consistently from easy to hard problems?
  - [CIRBench: Evaluating Large Language Models as LLVM IR Optimizers](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-1366#e4) (ICML 2026): Can models identify which of 20 passes produced a before/after IR pair?

**Controlled input injection probe** (`controlled-input-injection`, 5). Crafted content (distractors, partial guidance, attack payloads, decomposition prompts) is inserted into inputs to test a specific behavioural capacity.
  Use if: The inputs are deliberately constructed to elicit and measure one behaviour. Not if: The goal is graded robustness to generic noise (input-perturbation-stress-test).
  - [High-dimensional Analysis of Synthetic Data Selection](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-2940#e6) (ICLR 2026): Does covariance matching avoid selecting low-diversity collapsed samples and select more diverse samples (Recall, FID, KID)?
  - [Incentivizing Truthfulness and Collaborative Fairness in Bayesian Learning](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-3678#e1) (ICML 2026): Does truthful submission yield the highest DVF value for source 0 regardless of validation set size?

**Qualitative case study / post-mortem** (`case-study-walkthrough`, 16). A small number of trajectories, incidents or attacks are walked through in detail and mapped to explanatory principles.
  Use if: The evidence is narrative analysis of a few instances. Not if: The instances are aggregated into counts (failure-taxonomy).
  - [Seeing Through the Brain: New Insights from Decoding Visual Stimuli with fMRI](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-0728#e6) (ICLR 2026): Which attribute/relationship keywords does the search select, and does it recover them without spatial seeds?
  - [InfoTok: Adaptive Discrete Video Tokenizer via Information-Theoretic Compression](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1692#e9) (ICLR 2026): Does token usage follow information complexity within a video?

### Measurement validity and data audits

**Metric or judge agreement with human or ground truth** (`metric-and-judge-validation`, 8). Automatic metrics, LLM judges or pipeline detectors are correlated with human labels or held-out ground truth.
  Use if: The output is an agreement or correlation statistic for an evaluator. Not if: A theory-motivated mediator is correlated with performance (targeted-quantity-check).
  - [Overthinking Reduction with Decoupled Rewards and Curriculum Data Scheduling](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-4047#e11) (ICLR 2026): Is the NRP detector accurate (including out of domain), cheap, and are leading redundant tokens consistently penalized?
  - [Exploring Real-Time Super-Resolution: Benchmarking and Fine-Tuning for Streaming Content](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-1512#e8) (ICLR 2026): Which objective metrics agree with human subjective scores on the SR benchmark?

**Leakage, contamination and shortcut control** (`leakage-and-shortcut-control`, 5). The design tests whether results come from answer leakage, memorisation, self-sampling bias or shortcut questions.
  Use if: A named contamination path is measured or removed. Not if: A confound inside the method's own mechanism is isolated (confound-isolating-control).
  - [RefineStat: Efficient Exploration for Probabilistic Program Synthesis](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=iclr26-2454#e5) (ICLR 2026): Is RefineStat's performance due to memorization of benchmark programs?
  - [CIRBench: Evaluating Large Language Models as LLVM IR Optimizers](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=icml26-1366#e8) (ICML 2026): How do Transform equivalence rates change when credited only for Alive2 proofs?

**Dataset characterization and audit** (`dataset-characterization-audit`, 8). Descriptive statistics, difficulty comparisons or manual audits establish the properties and quality of a dataset.
  Use if: The subject of the experiment is a dataset, not a model. Not if: Models are scored on the dataset (many-model-leaderboard).
  - [Towards a Universal Causal Reasoner](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-3264#e5) (NeurIPS 2026): Do UniCo, CLadder and CaLM contain insufficient conditions, ambiguity or wrong answers?
  - [Token-to-Token Alignment of Text Embeddings for Semantic Blending](https://pengzhangzhi.github.io/ExperimentAtlas/experiment.html?id=neurips26-4801#e6) (NeurIPS 2026): Is BlendBench more complex and less spatially aligned than Morph4Data?

Labels outside the taxonomy ("other"): other:analytical-coverage-mapping (1)

## What it tests (`claim_type`)

What kind of claim does the experiment test? One primary, optionally one secondary. Do not mirror the design (a head-to-head table is comparative-performance only).

**Better than others** (`comparative-performance`, 235). ours is better than, matches, or is not worse than alternatives

**Efficiency** (`efficiency`, 97). needs less data, compute, memory, latency or parameters

**Scaling** (`scaling`, 19). how behaviour changes with scale; a functional form or extrapolation

**Generalization** (`generalization`, 131). holds on new domains, tasks, lengths, backbones or held-out conditions

**Robustness** (`robustness`, 121). holds under noise, corruption, attack, seeds or hyperparameters; includes calibration

**Attribution** (`attribution`, 153). a specific component or choice is responsible for the gain (credit assignment to parts of the method)

**Mechanism** (`mechanism`, 112). an explanation via internal representations, dynamics or a causal process (why, not which part)

**Theory check** (`theory-validation`, 28). an empirical check of a theoretical prediction or assumption

**Phenomenon** (`phenomenon`, 112). an exploratory observation or characterization of a behaviour

**Negative result** (`negative`, 25). something does not help, fails, or a prior claim does not hold

**Measurement validity** (`measurement-validity`, 23). the metric, judge, dataset or evaluation itself is valid (agreement with humans, no leakage)

**Safety and security** (`safety-security`, 9). safety, alignment, attacks, fairness or privacy properties

**Human judgement** (`human-quality`, 6). people prefer or rate the output higher

## Controls (`controls`)

Which controls does the paper STATE for this experiment? Only list what is stated; this axis records rigour.

**Matched compute** (`matched-compute`, 27). FLOPs, time, tokens, steps or calls held equal across arms

**Matched capacity** (`matched-capacity`, 20). parameters or model size held equal

**Matched data** (`matched-data`, 64). the same training data across arms

**Matched tuning** (`matched-tuning`, 6). baselines tuned with the same budget or protocol

**Same backbone** (`same-backbone`, 331). all arms share a base model or architecture

**Official baselines** (`official-baselines`, 63). baselines run from official code or reported numbers with matched settings

**Random control** (`random-control`, 13). a random or null replacement (random subspace, shuffled labels, random features)

**Oracle or bound** (`oracle-bound`, 20). an oracle, upper bound or trivial lower-bound baseline

**Multiple seeds** (`multiple-seeds`, 103). repeated runs with variance reported

**Significance test** (`significance`, 27). statistical test, confidence intervals or bootstrap

**Held-out test** (`held-out-test`, 37). selection on validation data, final results on untouched test data

**Human agreement** (`human-agreement`, 7). automatic scores validated against human labels

## How results are shown (`evidence_form`)

How is the result shown?

**Table** (`table`, 448). results table

**Curve** (`curve`, 241). metric vs a swept variable

**Scaling fit** (`scaling-fit`, 3). fitted scaling law

**Pareto** (`pareto`, 14). quality vs cost frontier

**Distribution** (`distribution`, 51). distribution, variance or box/violin plot

**Statistical test** (`statistical-test`, 23). significance test or confidence intervals

**Qualitative** (`qualitative`, 95). examples or samples

**Visualization** (`visualization`, 76). attention, embedding, attribution or internal visualization

**Theory overlay** (`theory-overlay`, 5). empirical results overlaid on a theoretical prediction

## Role in the paper (`role`)

What role does the experiment play in the paper?

**Main** (`main`, 263). a headline result

**Ablation** (`ablation`, 115). isolates components

**Analysis** (`analysis`, 197). understanding or diagnosis

**Sanity** (`sanity`, 26). a sanity check or diagnostic

**Appendix** (`appendix`, 96). only in the appendix
