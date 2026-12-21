---
name: top-conference-sota-narrative-en
description: Use when choosing or validating a research topic aimed at a top venue, deciding whether a benchmark and metric can carry a SOTA claim, combining two techniques (A+B), designing an efficiency trade-off or a math-based correction, shortening AI-assisted experiment iteration, simplifying a stitched-together method, shaping a paper narrative, auditing reviewer first impressions, or mining papers for the next idea.
---

# Top-Conference SOTA + Narrative

## Overview

The core formula:

```text
Top-venue acceptance ≈ Narrative + SOTA (a verifiable, quantified lead)
```

Neither half is optional. A novel idea without a striking, credible number rarely earns a careful read when submission volume is exploding, reviewer attention is thin, and AI tools may assist the first pass. A strong number without a natural narrative reads as benchmark stitching and fails the "why this way?" test.

This skill turns one complete AI-assisted research route into an executable process: choose the topic by benchmark and metric first, compress iteration time before anything else, innovate only through advanced A+B combinations, simplify before packaging once SOTA is reached, and finally audit the whole paper as a stage built for one insight. Literature reading is not an accessory; it is where the next idea comes from.

## Terminology

This skill uses established academic and engineering terms wherever possible (benchmark, baseline, ablation, Pareto frontier, iso-cost comparison, stage gate, kill criteria, claim–evidence mapping). Only two terms are working definitions of this skill; each is defined at first use and keeps one meaning throughout:

- **Explanatory burden**: how much extra explanation and evidence a component or step needs before a reviewer accepts that it is not arbitrary or dataset-specific. Heavier burden demands ablation or targeted experiments (Stage 6).
- **First-impression audit**: checking, in the reviewer's actual reading order (facade → abstract → intro → method → experiments), whether the paper's presentation corresponds front to back (Stage 8). The "stage" is only a metaphor to aid understanding, not a term of art.

Everything else (working narrative, candidate list, patchwork method, motivation quality levels) is plain descriptive language, not coined terminology. New content follows the same rule: prefer an existing term; if a new one is unavoidable, define it here first.

## When to Use

- An advisor gave a clear idea and you need to validate whether it is doable and worth doing.
- An advisor gave only a direction and you must find the topic yourself.
- Choosing between candidate topics for a top venue.
- A method already scores well but components keep piling up and the story will not come together.
- Starting an efficiency direction (inference or training efficiency) or a math-correction direction.
- A draft exists and abstract / intro / method / experiments need an alignment audit.
- Reading a paper to mine the next workable problem.

## When NOT to Use

- Pure theory, pure humanities interpretation, or data-curation work where the target venue does not judge primarily by quantified lead. Do not force the SOTA frame; borrow the narrative and first-impression audits instead (see "Translating the Frame for Non-SOTA Papers" at the end).
- The target is a workshop or journal judged on completeness and robustness rather than margin of lead. Lower the SOTA weight; raise the weight on ablations and boundary conditions.
- Any "SOTA" that requires fabricating, cherry-picking, or hiding data. That is not what this skill is for; see the red lines below.

## Red Lines (Read First; Everything Else Is Constrained by Them)

This route persuades only because the numbers are credible and the narrative is honest. The following practices destroy a paper in one discovery. They are prohibited:

1. **No fabrication, no cherry-picking.** SOTA must hold under the stated setting (data split, budget, hardware, number of seeds, date). Change the setting, change the claim. Reporting only the best seed, only a favorable subset, or tuning on the test set is not SOTA.
2. **No hiding material limitations.** Implementation detail may go to the appendix. Limitations that bound where the conclusion holds (applicability conditions, failure modes, extra cost) belong in the main text. "Move it to the appendix" applies to detail, never to unfavorable evidence.
3. **Every formula must do work.** Each formula maps to a claim, a design choice, or a testable prediction. Stacking formulas to overwhelm reviewers, or to pass an AI check without human comprehension, builds novelty on unverifiability. One reviewer who actually understands the math zeroes the paper's credibility. See `references/math-assumption-mining.md` for the correct use of the math route.
4. **Decorative components must pass ablation.** A module added to "look like a paper" either proves itself in ablation or gets deleted. The explanatory-burden audit (Stage 6) exists for this.
5. **Full cost accounting.** Efficiency papers report compute, latency, memory, energy, and implementation complexity in full. Offsetting algorithmic cost with system-level optimization is legitimate, but it must be stated and compared under equal conditions. System gains may not be passed off as algorithmic gains. See `references/efficiency-tradeoff-playbook.md`.
6. **Post-hoc narratives must be labeled and tested.** Scoring first and finding the unifying explanation afterward is a normal workflow, but the explanation must predict a new ablation or boundary phenomenon. If it predicts nothing, it is rhetoric, not a mechanism, and may not be written as one.

## Two Entry Points

### Entry A: The advisor gave a clear idea

Do not reinvent it. Have an AI coding agent (Codex, Claude Code, or similar) run three validations before committing:

1. **Prior-art check.** Has this idea, or its nearest neighbor, already been done? Who is closest, and exactly which cell do you differ in? (See the Positioning section of `references/literature-reading.md`.)
2. **Minimum validation experiment.** Smallest model, smallest data subset, lowest cost: does the core mechanism exist? (Stage 3.)
3. **Benchmark alignment.** On which benchmark and metric must this eventually lead? Who holds SOTA now, by how much, and what does reproduction cost?

If all three pass, enter the pipeline at Stage 2. If any fails, take the evidence back to the advisor. Do not silently switch topics or push through regardless.

### Entry B: The advisor gave only a direction

Run Stages 1–8 in full. The output of exploration is not a paper; it is an **evidence-backed candidate list**: one scorecard per candidate topic (template in `references/templates.md`), compared on the same scale before choosing.

## Stage 1: Topic Selection — Benchmark First, Idea Second

The most common beginner waste is reversing this order: inventing a self-consciously novel idea, then hunting for an experiment to prove it. Confirm the battlefield first, then design the weapon.

A topic worth aiming at a top venue has all of the following at once:

- **A mature, fair benchmark.** Public, fixed splits, used by multiple teams, results comparable. Audit fairness yourself: data leakage, splits contaminated by tuning, metrics that can be gamed (Goodhart), leaderboards saturated to noise-level gaps.
- **Mature baselines and prior work.** A reproducible strong baseline, ideally official code and weights. Without baselines, reviewers cannot judge your number, and neither can you.
- **Quantifiable metrics.** One or two primary metrics, unambiguously defined, fit for the abstract's first paragraph.
- **A main contribution that lands on a metric.** Your contribution must be statable as "on benchmark X, metric Y improves from A to B under equal conditions." A contribution that cannot land on a metric is not a main contribution on this route.

Why insist on SOTA:

- **Reviewing reality.** Submission volume keeps rising; attention per paper keeps falling. Without a striking performance figure at first glance, reviewers rarely have the patience to read through a novelty argument. AI-assisted reviewing weights automatically checkable items — such as whether each metric is SOTA — even more heavily.
- **The shape of AI capability.** AI is extremely weak at judging novelty automatically; ideas it proposes have almost always been done. But AI is quite strong at pushing metrics up. Choosing a task with explicit metrics assigns the work to the half AI is good at. If the metric genuinely reaches SOTA, the process necessarily produces at least one extractable new thing — an effective component, a ruled-out hypothesis, a boundary condition. That is where your novelty comes from.

Six scorecard dimensions (0–2 each; any zero eliminates the topic — do not let a total hide a zero):

| Dimension | Question | Zero signal |
|---|---|---|
| Benchmark | Mature, fair, unsaturated? | Self-built dataset with no external reference |
| Baseline | Reproducible strong baseline? | Only weak baselines to compare against |
| Metric | Quantifiable, hard to game? | Only qualitative demos |
| Gap | Distance to current SOTA reachable? | An order of magnitude away with no path |
| Iteration cost | How fast is one validation (Stage 3)? | One training run takes days |
| Resource match | Your compute / time / data sufficient? | Needs a cluster or private data you do not have |

## Stage 2: Draft Narrative Skeleton (Rough Version)

Before chasing scores, write a working narrative. Not for the final paper — as a steering wheel for component choices. One sentence:

```text
Existing methods fail in [quantifiable way] under [conditions] because of
[one concrete structural reason]; we propose [core idea], which improves
[primary metric] under [equal conditions].
```

If this sentence will not come, the topic is not yet understood. Go back to the literature (`references/literature-reading.md`); do not start experiments. The working narrative may change later, but record every change and the evidence that forced it. That record becomes intro material and the evidence chain that prevents post-hoc storytelling.

## Stage 3: Compress Iteration Time — Feedback Density Caps What AI Can Do

The ceiling on AI-assisted research is set by the density and frequency of feedback signals. If an idea takes days to validate, AI can only keep you company. If a round validates in an hour, AI can genuinely participate in the search.

Compression tactics, in priority order:

1. **Build the evaluation harness before the idea.** One command runs train (or load) → evaluate → metric table, with results logged in comparable form. Without a harness, every later step pays a manual tax.
2. **Small models first.** 1B rather than 3B, frozen backbone rather than full fine-tuning, no training rather than training, wherever possible. Confirm the mechanism's direction at small scale, then verify at scale. Label small-scale conclusions with their scale; they can flip when scaled, and the scaled verification is not optional.
3. **Diagnostic experiments before improvement experiments.** First measure whether the problem exists, how large it is, and on which samples. The diagnostic result is often a key figure in the paper.
4. **Decompose into modules; optimize one at a time.** Each module independently evaluable; each change attributable. Change three things at once and a score gain tells you nothing — ablation season will collect the debt.
5. **Proxy-metric ladder.** When full evaluation is slow, use subsets, short training, or cached features as proxies — after validating the proxy's correlation with the full metric, and recalibrating against the full metric regularly.
6. **Cache everything cacheable.** Features, embeddings, baseline predictions, preprocessing: compute once, store, and let later experiments pay only the incremental cost.

Set **kill criteria** in writing before starting: for example, "three small-model iterations with no directional improvement on the primary metric means stop," or "if one full validation exceeds X hours, drop scale first." Exploration without kill criteria gets dragged to death by sunk cost.

Minimum experiment-log fields: date, change (one sentence), setting (model scale / data / seed), primary metric, delta vs. previous best, verdict (keep / discard / pending scale-up). Template in `references/templates.md`.

## Stage 4: Innovate Only Through A+B — but Advanced A+B

Plain A+B (bolting two off-the-shelf techniques together) essentially never gets in. Even combinations later regarded as classics can be rejected on first submission: the combination itself is not a contribution. Reviewers ask why this combination, why now, and why nobody did it before. Four workable forms, ordered by difficulty and novelty:

### Level 1: Strong starting point A + try many B's

Take a sufficiently strong starting point A (possibly the open-source implementation of current SOTA) and systematically add candidate techniques B, screening for combinations that push the metric higher.

- Strength: easiest path to SOTA; exactly the systematic trial-and-error AI is best at.
- Risk: weakest novelty, heaviest explanatory burden. Stage 6 simplification and Stage 7 narrative must distill "found by trying" into "makes sense," and ablation must prove every surviving B is working.
- Use when: time is short and the goal is a first paper, or as exploration to map the component landscape.

### Level 2: Transfer mature technique A to an emerging isomorphic domain B

Find a thoroughly studied technique A, and a newer, underexplored technique or domain B that is essentially similar to A. Transfer A's advanced techniques to B, and do the research from B's context.

- The crux is arguing the isomorphism: in what structure are A and B equivalent, which of A's conclusions therefore carry over, and which must change because of B's specifics. The part that must change is your contribution.
- Risk: if the isomorphism does not hold, the paper is a forced transplant. First run a diagnostic showing B actually exhibits the class of problem A once solved.

### Level 3: Show why A and B normally cannot combine, then remove the barrier

Argue why A and B cannot normally be combined (incompatible interfaces, conflicting assumptions, cost explosion, training instability), then propose a method that removes that barrier and makes the combination feasible for the first time.

- The contribution is the characterization of the barrier and the means of removal, not A or B themselves. The barrier must be real and demonstrable: first produce evidence of how direct combination fails, then present the fix.
- Risk: the barrier is a straw man (someone already combined them, or the barrier does not exist). Check prior work before building; this is Entry A, step 1.

### Level 4: Unify A and B under a more fundamental C

Find two techniques A and B that look different but share a common structure, and unify them under a more fundamental, more powerful framework C, of which A and B are special cases.

- Highest novelty, hardest execution. C must yield predictions or capabilities that neither A nor B yields alone; otherwise it is a change of notation.
- Use when: deep accumulation and ample time. Never dress Level 1 work as Level 4 — reviewers see immediately whether C is doing any work.

Choose the level by three things together: time to deadline, your depth in A and B, and how clear the path to a score gain is. Higher is not better; matched to resources is better. Candidate evaluation table in `references/templates.md`.

Two specialized routes instantiate these levels, each with a full playbook:

- **The efficiency route** (common Level 1/3 form): take an algorithmic efficiency variant of an LLM module as baseline, relax the budget to buy performance, then offset the extra cost with a second resource-saving method. See `references/efficiency-tradeoff-playbook.md`.
- **The math-correction route** (common Level 2/4 form): enumerate an existing algorithm's hidden assumptions, find the mathematical unreasonableness, introduce a classic mathematical tool as a lightweight correction, and verify automatically. See `references/math-assumption-mining.md`.

## Stage 5: Reach SOTA, Then Find the Unifying Explanation

The order is: working narrative first (Stage 2), then modify and add components until the metric reaches SOTA, then come back and attempt a first-principles unifying explanation. Do not wait for perfect theory before starting; do not write the paper the moment the score lands.

Discipline while chasing scores:

- Change one variable at a time (Stage 3, tactic 4); log every run.
- When the score jumps, suspect leakage and setting drift before celebrating. Check: evaluation split contaminated? Baseline under equal budget? Seed variance larger than the gain?
- State SOTA claims with setting and date: "on [benchmark] [split], under [budget/hardware], primary metric B, above the previous best A ([source], as of [date])." A SOTA claim without a setting is advertising copy.

The unifying explanation must pass three tests:

1. **Coverage.** It explains why every retained component helps — or admits a component is engineering and accounts for it separately.
2. **Prediction.** It predicts an ablation or boundary phenomenon not yet run, and the run agrees.
3. **Brevity.** It is shorter than the component list itself. An explanation that cannot fit in one sentence has not unified anything.

If it fails any test, downgrade the claim to an empirical finding ("we observe …; the mechanism is not yet clear"). That is safer than an invented mechanism story, and fully acceptable at many venues.

## Stage 6: Simplification — Eliminate Explanation Burden

A method that just reached SOTA is usually a patchwork method: many components, convoluted steps, dataset-specific designs everywhere. Submitted as-is, every reviewer "why?" is a deduction. Simplification removes those deductions one by one.

For every step and component, ask three questions:

1. Will a reviewer ask "why do it this way — why not simply do that instead?"
2. Does it meet the standard of "needs almost no special explanation" — would a practitioner see it and find it natural?
3. Will a reviewer suspect "this component was designed specifically for this dataset / benchmark"?

Any component that fails goes into the processing queue. Try, in order:

- **Ablate.** Remove it; how much does the metric drop? No drop, or drop within noise — delete.
- **Replace.** Swap in a more standard, more natural approach. Metric holds — swap.
- **Search for simpler variants.** Have AI systematically try simpler forms (fewer hyperparameters, more standard structures, shorter pipelines) and drive explanatory burden to its minimum at no performance cost.
- **Add evidence.** If it cannot be deleted and cannot be explained, add a targeted experiment showing why it is necessary (for example, it acts only on one class of samples — and show that class).
- **Move to appendix.** Pure implementation-detail complexity (hyperparameter tables, engineering tricks) goes to the appendix with a one-line pointer in the main text. Material limitations are exempt from this move (Red Line 2).

The finish line: every component in the main text is either immediately natural, or carries a one-sentence reason plus an ablation number. Anything else is either not yet simplified or does not belong in the main text.

## Stage 7: Packaging and Organization — One Elegant Narrative Line

The simplified method needs a narrative line through it:

- **One natural, elegant motivation that states the core idea in a single sentence.** If it will not fit in one sentence, the thinking is not finished or the method is not simplified enough. Return to Stage 6; do not paper over it with prose.
- **Motivations come in three tiers. Aim for the first:**
  1. Hits the reviewer where they live: touches a problem people in the field have turned over in their minds, from a new angle. Even with limited generality, it leaves them thinking "that is illuminating."
  2. Smooth and reasonable: narrower generality, but reads cleanly, logic self-consistent, motivation and method fitting exactly.
  3. Obvious A+B / AI-flavored: the motivation exists only to introduce the method, and the reader instantly knows it was assembled. This tier must be rewritten.
- **Divide AI labor by role.** One model designs the upper narrative (motivation, storyline, relation to prior work); another connects the narrative to the technical implementation and verifies numbers; a third (or a fresh, memory-isolated conversation) plays reviewer and attacks. Which vendor's model does which job does not matter. Role separation and cross-checking do: whoever writes the story does not verify their own numbers.
- **Claim–evidence mapping.** Every intro claim has a corresponding method module, a corresponding experiment, and a location in the figures/tables. Table in `references/templates.md`. A claim with no counterpart gets an experiment added or gets deleted.

## Stage 8: The First-Impression Audit — a Paper Is a Stage for One Insight

A paper's figures, formulas, story, and language build a stage on which the insight you discovered performs. Reviewers do not see your whole body of work; they see the performance, infer from it what you truly mean to say, and align that inference with their own judgment. Many papers effectively have their score at first glance; many have it from the moment the motivation is written.

Check in the reviewer's actual reading order:

1. **The facade.** Typesetting, figures, tables: polished and professional. Appearance is the stage's front; crude figures make reviewers presume crude work. Generate figures from code, reproducibly; never pass off generated imagery as data figures.
2. **Abstract + intro at first glance.** Which motivation quality level (Stage 7)? Do the primary metric and SOTA number appear in the first paragraph? After the intro, the reviewer should hold a fuzzy but favorable picture of your framework — most of the score is already formed.
3. **Method corresponds to intro.** The method extends the intro: every idea promised in the intro has a module; every module in the method was foreshadowed in the intro. Mismatch reads as abrupt, as writing for writing's sake.
4. **Experiments echo and are rigorous.** Experiments check two things: whether they answer the intro's claims, and whether they are rigorous and sufficient (strong baselines, equal budgets, ablations, variance, boundary conditions). Good experiments read with a sense of "yes, that is how it must be."
5. **Overall smoothness.** A stage may have defects, but it must read smoothly. Smoothness comes from front-to-back correspondence, not from hiding defects; honestly stated defects with clear boundaries increase credibility. Ideally, workers in adjacent fields take away some inspiration — judgment of a performance is subjective, but good performances reliably draw more positive response. Papers are the same.

The detailed checklist, plus how to infer a reviewer's real judgment from their comments, is in `references/reviewer-first-impression.md`.

## Literature Reading: Where the Next Idea Comes From

Reading papers is not for writing related work; it is for positioning, mining assumptions, and finding the next problem. Dissect each closely-read paper in five parts: Positioning, Motivation, Method, Experiment, Extension. Extension is the point: what did this paper solve, what did it leave, and which directions are worth pursuing — each stated with its scientific question, why it matters, the phenomenon it rests on, a possible approach, a minimum validation experiment, the expected result, and what result would falsify it. Let the AI keep negating itself; you find problems, thinking, and ideas in that process.

Two disciplines:

- **Always read the paper yourself in the end.** AI dissection is scaffolding; research taste grows only from reading originals. Prioritize CCF B and above, and highly cited work.
- **Verify every number and citation the AI gives against the original** (page, figure/table number, metric value). Anything unverified does not enter your notes, let alone your paper.

The full prompt template is in `references/literature-reading.md`, ready to copy.

## Decision Gates and Stop-Loss

Pass a gate at the end of each stage. If a gate fails, stop and deal with it; do not charge ahead carrying the problem.

| Gate | Pass standard | If it fails |
|---|---|---|
| Topic gate | Scorecard has no zero | Change topic, or lower the target venue |
| Validation gate | Minimum experiment shows the mechanism exists | Return to literature for a new hypothesis, or apply kill criteria |
| Results gate | SOTA under equal conditions, or close with a clear path | Diagnose the gap's source; with no path, pivot to a narrative/diagnostic paper |
| Simplification gate | Every main-text component natural or ablation-backed | Keep simplifying, or delete components and accept a small score cost |
| Narrative gate | Core idea in one sentence; motivation not tier 3 | Return to Stage 6/7; do not fix with prose |
| Presentation gate | Claim–evidence table has no empty cells | Add experiments or delete claims |

Applying kill criteria is not failure. Killing a topic during exploration costs days; discovering halfway through writing that the benchmark is unfair or the mechanism does not exist costs months. Scorecards and kill criteria exist to make failure earlier and cheaper.

## Deliverable at Each Stage

An agent executing this skill leaves a checkable artifact at each stage, not just a verbal conclusion:

- Stage 1: candidate-topic scorecards (including the benchmark-fairness audit).
- Stage 2: one-sentence working narrative + revision record.
- Stage 3: evaluation harness (one command to metrics) + experiment log + kill criteria.
- Stage 4: A+B candidate table (level, path, risk, minimum validation).
- Stage 5: SOTA claim sentence (with setting and date) + three-test result for the unifying explanation.
- Stage 6: explanatory-burden list (three questions per component, with processing outcome).
- Stage 7: one-sentence motivation + claim–evidence mapping table.
- Stage 8: first-impression auditlist, item by item.
- Literature: one five-part dissection card per closely-read paper; Extension directions enter the candidate list.

All templates are in `references/templates.md`.

## Common Mistakes

- **Idea first, benchmark later.** Reversed order; however good the idea, there is no battlefield.
- **Manufacturing SOTA against weak baselines.** Reviewers supply the strong baseline themselves, and the paper collapses.
- **Grinding on with slow iteration.** Days per validation: AI cannot help, and you get only a few tries. Compress time first.
- **Writing Level 1 work as Level 4.** A unifying framework C that does no work is visible at a glance.
- **Submitting the patchwork method.** No simplification pass; every component is a target for "why?"
- **Feeling good about a tier-3 motivation.** Have a memory-isolated model or a peer read page one of the intro and ask, "does this look assembled?"
- **Formula volume.** See Red Line 3. Many formulas do not mean deep mathematics; working formulas do.
- **Hidden cost accounting.** The most common death of efficiency papers; see Red Line 5.
- **Reading only AI summaries.** Taste does not grow, and numbers may be fabricated.
- **No kill criterion.** Sunk cost drives until the deadline forces the admission.

## Rationalization Table (Hear These, Stop)

| Claim | Reality |
|---|---|
| "The idea is novel; slightly weaker performance is fine." | Reviewers will not read as far as the novelty. Numbers first, then novelty. |
| "This component is hard to explain, but it gains points." | Explanatory burden is repaid with interest at review time. Simplify or ablate first. |
| "Put the limitation in the appendix; keep the main text clean." | Hiding a material limitation in the appendix is misleading. Appendices hold implementation detail. |
| "More formulas look more mathematical." | Working formulas look deep; stacked formulas look insecure. |
| "The offset system cost does not need counting." | Full accounting, or the efficiency claim does not hold. |
| "The strong baseline is too strong; compare with weaker ones first." | Reviewers will add the strong baseline. Compare against it yourself first. |
| "The AI said the paper does it this way." | Verify against the original. AI paraphrase does not enter a paper. |
| "One more run and we hit SOTA." (past the kill criterion) | The kill criterion was written for exactly this moment. Execute it. |

## Translating the Frame for Non-SOTA Papers

Diagnostic, measurement, resource, and digital-humanities papers have no leaderboard, but the same logic translates:

- "SOTA" becomes a **decisive quantified finding**: a number nobody has measured before, or that was measured wrong, with confidence intervals and boundary conditions. First-glance impact comes from the number's unexpectedness and verifiability.
- "Benchmark" becomes **fair comparison design**: paired comparisons, common subsets, conservative bounds — so reviewers cannot overturn the conclusion with "your comparison is unfair."
- A+B levels apply unchanged: transferring a mature field's measurement method to new material (Level 2), or showing why two standard tools cannot be combined directly and giving the fix (Level 3), are strong forms for such papers.
- Simplification, narrative, and the first-impression audit apply as-is. Claim–evidence mapping matters even more here, because no leaderboard speaks for you.

## References

- `references/literature-reading.md` — the full literature-reading prompt (Positioning / Motivation / Method / Experiment / Extension) and verification discipline.
- `references/efficiency-tradeoff-playbook.md` — the four-step efficiency route and cost-accounting rules.
- `references/math-assumption-mining.md` — hidden-assumption mining, mathematical correction, low-cost validation.
- `references/reviewer-first-impression.md` — first-impression auditlist, motivation-tier self-test, inferring reviewers' real judgment from their comments.
- `references/templates.md` — scorecard, experiment log, A+B candidate table, explanatory-burden list, claim–evidence table, and all other templates.
