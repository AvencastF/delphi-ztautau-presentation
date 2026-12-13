---
layout: model
---

# Result: significance from pseudo-experiments <span class="prelim">preliminary</span>

::stage::

<p class="rq"><b>Question</b>How often would a state at the bound give data as far from the bound as observed?</p>

<div class="cols" style="--cols: minmax(0, 1.42fr) minmax(0, 1fr); gap: 26px; height:auto; margin-top:16px">
<NullCurves />
<div>
<div class="rp"><b>Null hypothesis: a state at the bound</b><p>pseudo-experiments generated at the bound</p><p>up to <LaTeX formula="5\times10^7" /> per test, <strong>full fit on each</strong></p><p>two other states at the bound: same curve (faint)</p></div>
<div class="rp"><b>Test statistic <LaTeX formula="\sqrt q" /></b><p>distance of the fit from the bound, in units of <LaTeX formula="\sigma" /></p></div>
<div class="rp"><b><LaTeX formula="p" />-value and significance</b><p>fraction of pseudo-experiments above the data (point)</p><p>dashed: extrapolation of the tail</p></div>
<div class="rp"><b>Asymptotic approximation (grey)</b><p>valid for the fixed-axis expressions</p><p>optimal CHSH: <LaTeX formula="5.8\sigma" />; pseudo-experiments: <strong><LaTeX formula="5.2\sigma" /></strong></p></div>
</div>
</div>

<p class="rline" style="margin-top:14px">95% intervals of the significance: 4.89–5.31 (combination of <LaTeX formula="k" />–<LaTeX formula="r" /> and <LaTeX formula="k" />–<LaTeX formula="n" />), 5.04–5.40 (optimal CHSH)</p>

<!--
Since the claim rests on these significances, here is how they are obtained.

For each test we place the state exactly at the bound: a state that is just separable, or just local. We generate simulated experiments from it, with the statistical fluctuations of our sample and with the systematic uncertainties varied. Each one is refitted, with a linearised step that we validated against the full fit. The curves show the fraction of these experiments that land at least as far from the bound as the horizontal axis says. The point is where the data are.

For the witness, on the left, twenty thousand experiments are enough to see that the data are far outside.

For the two fixed-axis expressions, the curves follow the thin grey line, the Gaussian expectation, as they should for linear quantities.

On the right, the best-axes CHSH. The curve lies clearly above the Gaussian line. This is the effect of the maximisation that I described. Had we used the Gaussian formula, we would quote 5.8 sigma. The correct number is 5.2.

At five sigma one is counting single events: five out of fifty million for CHSH, four out of twenty million for the mean. The ranges on the slide are the statistical uncertainty of those counts.
-->
