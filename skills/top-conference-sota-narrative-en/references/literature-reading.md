# Literature Reading: The Five-Part Dissection Prompt

Purpose: when reading a paper closely, have AI dissect it in a fixed structure while you hunt for the next problem in the Extension section. The dissection is scaffolding; always read the original yourself in the end to build research taste. Prioritize CCF B and above, and highly cited work.

## How to Use

1. Give the AI the paper PDF or full text with the prompt below.
2. Verify the output item by item: do numbers, figure/table references, and citations match the original? Delete or correct anything that fails verification; do not carry wrong notes forward.
3. For each Extension direction, estimate the minimum validation cost. Worthwhile directions enter the candidate list and get screened again with the topic scorecard (see `templates.md`).

## The Prompt (Copy-Ready)

```text
Dissect this paper in the five parts below. Requirements:
- Attach a source to every number and conclusion (section / figure /
  table number). Do not fill gaps from impression.
- Where the paper does not say something, write "not stated in the
  paper" explicitly. Do not promote guesses to facts.
- Separate the authors' claims from your inferences; label inferences
  as inferences.

[1. Positioning]
1. What field is this paper in? Which sub-problem exactly does it solve?
2. What are the task's Input, Output, Objective, Constraints, and
   Evaluation Metrics?
3. Before this work, what were the mainstream solutions? Classify them
   by technical route, not as a mere list of related papers.
4. Which prior work does this paper inherit from? Compared with the
   nearest work, what is the essential difference?

[2. Motivation]
1. What scientific problem are the authors solving?
2. Why is this problem worth solving?
3. Lay out the logic by which the idea arose:
   Existing Problem -> Observation -> Question -> Hypothesis -> Solution,
   stating the basis of each step (data, theory, or intuition).

[3. Method]
1. Show the complete process from Input to Output.
2. Which parts are direct reuse of existing methods? Which parts are
   genuinely new design?
3. Why did the authors choose this design? What alternatives exist?
   Did the authors discuss alternatives, and why were they rejected?

[4. Experiment]
1. For each experiment: what question does it ask, which baselines,
   which metrics, what results, and what conclusion do the authors
   draw from it?
2. Which claims have direct experimental support, and which have no
   corresponding experiment?
3. Do ablations cover every new component? Are variance / seed counts
   reported? Are comparisons made under equal budgets (data, compute,
   parameters)?

[5. Extension] (the point of the exercise)
1. Which problems does this paper solve? Which does it leave unsolved?
2. Are there dimensions of the current method that deserve more
   attention? (For example: it optimizes accuracy — at what cost?
   Under what conditions does it fail? Where do its hidden assumptions
   break?)
3. Propose 3-5 directions worth exploring further. For each:
   - What is the scientific question?
   - Why is it worth doing?
   - On what phenomenon is it based (point to the specific result or
     gap in the paper)?
   - What is a possible approach?
   - How would the minimum validation experiment work (smallest model,
     smallest data, lowest cost)?
   - What result do you expect to observe?
   - What result would falsify the idea?
4. For each direction above, argue the other side once: why might it
   not hold? Has prior work already done it, might the mechanism not
   exist, is validation too expensive?
   (Let the AI keep negating itself; you find problems, thinking, and
   ideas in that process.)
```

## Three Things You Do Yourself Afterward

1. **Read the original yourself**, at minimum abstract, intro, method figure, main results table, and limitations. Where the AI dissection and your own reading diverge is the most informative spot: either the AI erred, or the authors wrote ambiguously. Both carry information.
2. **Write Extension directions into the candidate list**, tagged with source paper and minimum validation cost. Clean the pool regularly with the topic scorecard; do not let it only grow.
3. **Record the paper's narrative craft**: which motivation quality level (see Stage 7 of the main SKILL), how the intro foreshadows, how the method corresponds, how experiments echo. How good papers build their stage transfers; that is part of research taste.

## Common Misuses

- Reading only the AI summary, never the original: numbers may be fabricated, and taste does not grow.
- Positioning as a paper list without technical routes: no map of the landscape, no visible openings.
- Extension directions without falsification conditions: an unfalsifiable direction is a wish, not a research plan.
- Citing AI inferences as author claims: caught in related work, it costs your credibility.
