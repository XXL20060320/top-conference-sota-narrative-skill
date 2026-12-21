# The Efficiency Route: Shifting the Budget Trade-off Twice

Applies to: LLM inference efficiency, training efficiency, and similar directions. The route is essentially A+B (Level 1/3 in Stage 4 of the main SKILL): first shift the budget toward performance, then pull the cost back with a second technique, ending with higher performance at equal cost.

## The Four Steps

### Step 1: Pick a module; find its algorithmic efficiency variant

Choose an LLM module design or training stage (corresponding to inference-efficiency, training-efficiency, and similar directions) and find the **algorithmic** efficiency variant for that part as your baseline starting point — methods that change the computation structure, such as token pruning or sparse attention.

Keep the two layers distinct:

- **Algorithmic efficiency**: changes what is computed and how much (token pruning, sparse attention, low-rank approximation, early exit, quantization-aware design). This is where a paper contribution can land.
- **System efficiency**: changes how fast the same computation runs (flash attention, kernel fusion, custom kernels, scheduling). This is engineering. It may be used (Step 3), but presented alone as an algorithmic contribution it draws the verdict "this is systems work, and mature implementations exist."

When choosing the variant, confirm: a public implementation exists or it is reproducible; the metric conventions are clear (how FLOPs / latency / memory are measured); and the performance–cost curve has room to move. A variant already pressed against the Pareto frontier leaves Steps 2–3 nowhere to go.

### Step 2: Relax the budget; buy performance

Starting from that efficiency variant as baseline, relax the compute budget in some details to buy a modest performance gain — shifting the trade-off point. Typical shape: compute up roughly 10%, score up roughly 5% (illustrative numbers only; your measurements decide).

The output is an intermediate method that is "better but more expensive." It is not itself a contribution; it is the target prepared for Step 3. Record precisely: where the extra cost sits (which module, which cost type), how large it is, and on which samples or tasks the performance gain appears.

### Step 3: Add a resource-saving method; offset the extra cost

Introduce a second, existing resource-saving method as A+B and eliminate the extra consumption from Step 2, ideally losslessly or with minimal loss. Watch the score drop carefully.

A general approach: optimize at the system level and absorb the extra overhead with system means, losslessly. Such methods are plentiful, AI models are very good at this kind of optimization, and custom low-level kernels are on the table. An algorithmic second saver that complements the first also works (for example, relaxing the attention budget on one side while token pruning saves it back on the other).

You now hold a "new" algorithm: compute consumption equal to or better than the old algorithm, with higher effectiveness. Note the condition under which that sentence holds: full cost accounting (next section). The offset cost must genuinely be offset, not re-measured under a friendlier convention.

### Step 4: Writing — turn the maneuver into research

Writing Steps 1–3 verbatim as a paper is too naked; it invites rejection and, frankly, leaves the scientific content unstated. The fix is not disguise. It is extracting the real research questions:

- Why did relaxing the budget in Step 2 gain performance? It locates the original variant's bottleneck — what information was over-compressed, which assumption was too strong. That is a diagnostic finding.
- Why is the Step 3 offset nearly lossless? It reveals an exchangeable structure between two kinds of cost. That is a mechanism explanation.
- Under what conditions does the resulting method hold, and where does it fail? That is the boundary.

Organize the narrative around these three points (Stage 7 of the main SKILL). Every other module change passes ablation or gets deleted (Red Line 4). The writing effort goes into presenting the budget shift as "bottleneck localization + structural exchange," not into decoration. Packaging decides acceptance only when what is packaged stands on its own.

## Cost-Accounting Rules (Red Line 5, Expanded)

An efficiency claim's credibility comes entirely from accounting conventions. Report all of the following, under the same conventions as the baseline:

| Cost | How to report |
|---|---|
| Theoretical compute | FLOPs / MACs, with the counting method and conditions such as sequence length |
| Measured latency | Same hardware, batch size, precision; mean and variance; measured after warmup |
| Memory | Peak memory, including state such as KV cache |
| Training cost | If the method involves training or fine-tuning: GPU-hours and data volume |
| Implementation complexity | Dependence on custom kernels, specific hardware, extra preprocessing — deployment cost, stated plainly |
| Accuracy cost | Performance metrics under the same evaluation setting as the baseline, with seed variance |

Comparison forms, in priority order:

1. **Iso-cost comparison**: performance at equal cost (the shape of your main claim).
2. **Iso-performance comparison**: cost at equal performance.
3. **Pareto curve**: multiple budget points connected, proving you did not pick one favorable point. Single-point claims draw the most suspicion; give a curve when you can.

Prohibited: reporting FLOPs without latency (common with sparse methods), comparing latency across different hardware, excluding preprocessing or custom-kernel cost, and passing system-optimization gains off as algorithmic gains without disclosure.

## Self-Check

- [ ] Is the baseline an algorithmic variant, and a strong baseline in its direction?
- [ ] Is Step 2's extra cost quantified (where, how much)?
- [ ] After Step 3's offset, is total cost ≤ baseline under identical conventions?
- [ ] Does the performance gain exceed seed variance?
- [ ] Is there a Pareto curve, or at least two budget points?
- [ ] Does the narrative present bottleneck and structural exchange, rather than "we adjusted the budget"?
- [ ] Has every decorative module passed ablation?
