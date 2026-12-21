# The First-Impression Audit: Self-Audit from the Reviewer's Seat

The principle is in Stage 8 of the main SKILL: a paper is a stage built for one insight. Reviewers infer from the performance what the author truly means to say, and align that inference with their own judgment. The score forms largely at first impression: after abstract and intro, the reviewer holds a fuzzy picture of the framework and a preliminary score; method and experiments mostly confirm or overturn that feeling.

## Checklist in Reading Order

### 1. The Facade (30 seconds)

- [ ] Clean typesetting, legible figures and tables, readable font sizes, no obvious template errors.
- [ ] The first figure (teaser / architecture) shows at a glance what the method does.
- [ ] Table numbers aligned, main results marked, baselines complete.
- [ ] Figures generated from code and reproducible; no generated imagery passed off as data figures.

A crude facade makes reviewers presume crude work; buying that back takes double the evidence.

### 2. Abstract (1 minute)

- [ ] First two sentences state the problem and why it matters.
- [ ] The core idea appears in one sentence (the Stage 7 one-sentence motivation).
- [ ] Primary metric and numbers appear, with the comparison target ("from A to B," not B alone).
- [ ] No claim promised in the abstract that the body cannot deliver.

### 3. Intro (5 minutes — where the score is set)

- [ ] Motivation is tier 1 or tier 2 (self-test below), not tier 3.
- [ ] The chain Existing Problem → Observation → Question → Hypothesis → Solution is complete, each step grounded.
- [ ] The difference from the nearest prior work is stated in the intro, not deferred to related work.
- [ ] Every contribution bullet has a corresponding experiment (claim–evidence table has no empty cells).
- [ ] After the intro, without reading the method, a reader can recount the method's rough shape.

### 4. Method (verifying the intro's promises)

- [ ] Every foreshadowing in the intro has a module; every module was foreshadowed.
- [ ] Every component is immediately natural, or carries a one-sentence reason plus an ablation number (the Stage 6 simplification gate).
- [ ] Formulas do work; notation is consistent (see Rule 2 in `math-assumption-mining.md`).
- [ ] Implementation detail in the appendix; material limitations in the main text.

### 5. Experiments (verifying claims and rigor)

- [ ] Every intro claim has a corresponding experiment; every experiment answers a clear question.
- [ ] Baselines are strong, budgets equal, conventions identical.
- [ ] Ablations cover every new component; variance and seed counts reported.
- [ ] Boundary conditions or failure modes are stated, not only successes.
- [ ] The reading produces "yes, that is how it must be": results match the intro's predictions, and mismatches are explained.

### 6. Overall

- [ ] The paper reads smoothly, and the smoothness comes from front-to-back correspondence, not from hidden defects.
- [ ] Someone from an adjacent field takes away an insight: an observation, a diagnostic method, a boundary condition.
- [ ] No sentence exists merely to sound impressive while being undeliverable.

## Motivation-Quality-Level Self-Test

Give page one of the intro to someone who has not seen the work — a peer, or a memory-isolated fresh model conversation — and ask exactly three questions:

1. "Why did the authors do this?" — No answer, or "to combine A and B," means tier 3.
2. "Had you thought about this problem before?" — Thought about it, and the authors' angle is new: tier 1. Had not, but it seems reasonable: tier 2.
3. "What do you guess the method looks like?" — A close guess means motivation and method align; no guess at all means the method will read as abrupt.

The fix for tier 3 is not better prose. Return to Stages 6/7 of the main SKILL: simplify the method, re-extract the motivation. Prose can polish tier 2; it cannot rescue tier 3.

## Inferring the Reviewer's Real Judgment from Comments

Authors must infer, from reviewer comments, the reviewer's real judgment of the paper — which often is not exactly what the comments literally say. Read comments in three layers:

1. **Surface requests.** The experiments to add and wording to fix, as literally stated. Add what can be added; give reasons for what cannot.
2. **Underlying concern.** Behind each comment usually sits an unspoken worry. "Baselines are not strong enough" underneath means "I suspect your gain is an artifact of comparison." "Motivation unclear" means "I think this is assembled." "Missing ablations" means "I do not believe every component is working." Responses must address the underlying concern; the surface request is only its carrier.
3. **Overall leaning.** Tone and structure reveal the score band. Itemized small faults with no fatal challenge usually means borderline-positive. One core point attacked repeatedly means borderline-negative, and that point needs a frontal resolution, not itemized small fixes.

Response principle: first concede what is correct, then answer the underlying concern with evidence, then discuss surface changes. Do not debate the reviewer's feelings ("the motivation is actually clear"); give new evidence that changes the feeling (a diagnostic figure, an alignment experiment).

Symmetrically, when writing, predict these three layers: for every point that could be challenged, plant the evidence in the main text in advance, so the reviewer's underlying concern is dissolved before it forms. That is the entire purpose of the first-impression audit.
