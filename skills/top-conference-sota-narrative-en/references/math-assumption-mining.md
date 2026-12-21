# The Math Route: Hidden-Assumption Mining and Lightweight Correction

Applies when: an existing algorithm looks mature, but some part of it "feels wrong." This route is a common Level 2/4 A+B form (Stage 4 of the main SKILL): a mature technique's assumptions fail in a new context, or a more fundamental framework corrects an assumption two methods share.

The core chain:

```text
Existing algorithm -> enumerate and mine hidden assumptions
  -> find the mathematical unreasonableness
  -> introduce a classic mathematical tool
  -> build a lightweight correction algorithm
  -> verify effectiveness automatically
```

## Step by Step

### 1. Enumerate hidden assumptions

Write out every step of the target algorithm and ask of each: what does this step take for granted? Common hiding places:

- Distributional assumptions (Gaussian, i.i.d., stationary, symmetric);
- Linearization / first-order approximation (at what scale do the dropped higher-order terms stop being negligible?);
- Normalization choices (divided by what, why that quantity, do the units check out?);
- Aggregation choices (mean, max, softmax temperature — what weighting structure is assumed?);
- Order and symmetry (should swapping inputs change the result? Does the algorithm guarantee the right behavior?);
- Boundary behavior (as inputs approach 0 / infinity / degenerate cases, does the formula stay sane?);
- Scale invariance (inputs scaled by k: how should the output change, and how does it actually change?).

Deliverable: an assumption list, each item marked with whether the original paper states it and under what conditions it holds.

### 2. Find the mathematical unreasonableness

For each assumption, construct a concrete input that violates it with quantifiable consequences: error amplification, vanishing or exploding gradients, ranking flips, probabilities that no longer normalize. "Unreasonableness" without a quantifiable consequence is an aesthetic opinion, not a research problem.

Priority: failure regions that occur often in real data over regions reachable only by extreme constructions; consequences that land on the primary metric over consequences confined to intermediate quantities.

### 3. Introduce a classic mathematical tool

Correct the unreasonableness with a classic, mature mathematical tool. Classic tools have known properties, are checkable by reviewers, and place the novelty in "why this tool belongs here" rather than in the tool itself. Illustrative shapes: optimal transport in place of pointwise distance, manifold distance in place of Euclidean distance, Bayesian shrinkage in place of raw frequencies, spectral methods in place of heuristic weights. (Shapes only; your problem decides the actual tool.)

The argument must state three things: where the original assumption breaks, which property of the tool repairs exactly that break, and what new assumptions the tool itself introduces. New tools have assumptions too; hiding them gets caught.

### 4. Build a lightweight correction

The correction must be lightweight: local change, pluggable, extra cost quantifiable. A "correction" that rewrites the whole algorithm usually means you are actually building a new method — then run the main SKILL pipeline at new-method standard.

### 5. Verify automatically, in three layers

Order is not negotiable:

1. **Constructed verification.** On the counterexamples and failure regions from Step 2, does the correction remove the unreasonable consequence? (No real data needed; cheapest layer.)
2. **Small-scale real verification.** On a small model or subset, does the primary metric improve directionally?
3. **Full verification.** Equal-condition comparison against the original algorithm and strong baselines, with variance reported.

## Two Rules of Thumb

### Rule 1: Low-cost validation first

Do not let validating ideas become the agent's bottleneck. 1B rather than 3B, no training rather than fine-tuning, constructed data rather than real data — get the idea running first, scale afterward. The math route's advantage is precisely that its first verification layer (constructed counterexamples) costs almost nothing. Use it to kill most assumption-mining candidates before spending on real experiments.

### Rule 2: Formulas must do work (Red Line 3, expanded)

Coming at the problem mathematically is right: mathematical improvements are the most fundamental and the most checkable. But "burying reviewers in formulas" uses that advantage backwards. The correct standard:

- Every formula corresponds to a claim: it defines something, derives something, or predicts something — at least one of the three, stated next to the formula.
- Every derivation step is followable; skipped steps give a reason (which assumption, which inequality).
- Notation is defined before use and consistent throughout; one symbol never denotes two quantities.
- Theoretical conclusions land on testable predictions: for example, "after correction, error should shrink as X grows" — then measure X in the experiments.
- Deleting any formula should leave a visible break in the argument chain. A formula whose deletion changes nothing is decoration. Delete it.

Reviewer mathematical depth varies, and AI may assist formula checking; both are facts. Your defense is that the formulas genuinely hold and genuinely work — then the conclusion stands no matter who checks, or how. A sense of profundity built on unverifiability collapses to zero at the first reviewer who truly understands.

## Self-Check

- [ ] Is the assumption list written out, each item with its conditions of validity?
- [ ] Does the unreasonableness have a concrete counterexample with quantifiable consequences?
- [ ] Have you estimated how often the failure region occurs in real data?
- [ ] Is the introduced tool classic, and are its own new assumptions disclosed?
- [ ] Is the correction lightweight, local, and cost-quantifiable?
- [ ] Were the three verification layers run in order?
- [ ] Does every formula do work (define / derive / predict — at least one)?
