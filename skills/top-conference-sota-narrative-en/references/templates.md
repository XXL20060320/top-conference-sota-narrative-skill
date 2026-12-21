# Templates

Copy any template directly into notes or experiment records. A template earns its keep by forcing checkable content; a cell you cannot fill is a place you have not thought through. Do not fill cells with boilerplate.

## 1. Topic Scorecard (Stage 1)

```markdown
# Candidate topic: [one sentence]
Source: [advisor-given / literature Extension / own observation]   Date:

## The battlefield
- Benchmark: [name, split, scale]
- Fairness audit: leakage? split contamination? gameable metric?
  saturated leaderboard?
- Current SOTA: [method, source, number, date]
  Strong baseline reproducible? [code / weights]
- Primary metric: [one or two, with definitions]
- Main-contribution landing sentence: on [benchmark]'s [metric],
  from [A] to [B] (equal conditions)

## Scores (0-2; any zero eliminates)
| Dimension | Score | Basis |
|---|---|---|
| Benchmark mature and fair | | |
| Baseline reproducible | | |
| Metric quantifiable, hard to game | | |
| Gap to SOTA reachable | | |
| Iteration cost low | | |
| Resource match (compute / time / data) | | |

## Kill criteria lines
- Minimum validation: [how, how long]   If it fails: [drop / pivot]
- Score-gain path hypothesis: [what the gain comes from]
Verdict: [do / do not / lower target venue]   One-sentence reason:
```

## 2. Rough Narrative and Revision Record (Stage 2)

```markdown
Working narrative v1 (date):
Existing methods fail in [quantifiable way] under [conditions] because
of [structural reason]; we propose [core idea], improving [primary
metric] under [equal conditions].

Revision record:
- v2 (date): changed [what], forced by [which evidence].
```

## 3. Experiment Log (Stages 3/5)

```markdown
| Date | Change (one sentence) | Setting (scale / data / seed) | Primary metric | vs. best | Verdict |
|---|---|---|---|---|---|
| | | | | | keep / discard / pending scale-up |

Discipline: one variable at a time; a score jump triggers a leakage
and setting-drift check first.
SOTA claim sentence: on [benchmark split], under [budget/hardware],
[metric] = [B], above the previous best [A] ([source], as of [date]).
```

## 4. A+B Candidate Table (Stage 4)

```markdown
| Candidate | Level (1-4) | A | B | Why combinable / isomorphism basis / barrier / unifying frame | Score-gain path | Main risk | Minimum validation |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

Choose the level by: time to deadline, depth in A and B, clarity of
the score-gain path. Level 3 must first prove the barrier is real;
Level 4's C must predict what neither A nor B predicts.
```

## 5. Explanation-Burden List (Stage 6)

```markdown
| Component / step | Invites "why not simply do that"? | Immediately natural? | Looks dataset-specific? | Processing (ablate / replace / simplify / add evidence / appendix) | Metric after processing |
|---|---|---|---|---|---|
| | | | | | |

Finish line: every main-text component is immediately natural, or
carries a one-sentence reason plus an ablation number.
```

## 6. Claim–Evidence Alignment Table (Stages 7/8)

```markdown
| Intro claim | Method module | Experiment | Figure/table location | Status |
|---|---|---|---|---|
| | | | | delivered / experiment needed / delete claim |

Empty cells: add the experiment or delete the claim. No empty cells
at submission.
```

## 7. One-Sentence Motivation (Stage 7)

```markdown
One sentence: the root of [problem] is [structural reason]; we
[core idea], and so [quantified result].
Self-test: give intro page one to someone new; ask the three
questions (see reviewer-first-impression.md).
Motivation tier: [1 hits home / 2 smooth / 3 assembled]
Tier 3 returns to Stages 6/7.
```

## 8. Literature Dissection Card (Literature Reading)

```markdown
# [Paper title] ([venue year], citation count)
Positioning: field / sub-problem; Input/Output/Objective/Constraints/
  Metrics; technical-route classification; essential difference from
  the nearest work.
Motivation: scientific problem; why it matters;
  Problem -> Observation -> Question -> Hypothesis -> Solution.
Method: full Input -> Output process; reuse vs. new design;
  why this design, what alternatives.
Experiment: per experiment (question / baselines / metrics / results /
  conclusion); claim-experiment alignment; ablations and variance.
Extension: what is solved, what is left; 3-5 directions (question /
  value / phenomenon basis / approach / minimum validation / expected
  result / falsification condition); counter-argument for each.
Own-reading verification: [date] read the original; divergences from
  the AI dissection: [none / list]
Directions entering the candidate list: [ids]
Minimum validation cost: [estimate]
```

## 9. Stage-Gate Record (End of Each Stage)

```markdown
| Gate | Date | Passed? | Evidence | Handling if failed |
|---|---|---|---|---|
| Topic gate | | | scorecard, no zeros | |
| Validation gate | | | minimum experiment result | |
| Results gate | | | SOTA claim sentence | |
| Simplification gate | | | explanatory-burden list cleared | |
| Narrative gate | | | one-sentence motivation + tier | |
| Presentation gate | | | alignment table, no empty cells | |
```
