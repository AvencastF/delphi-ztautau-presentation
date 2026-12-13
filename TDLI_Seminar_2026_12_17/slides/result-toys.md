---
layout: model
---

# Result: significance from pseudo-experiments <span class="prelim">preliminary</span>

::stage::

<p class="rq"><b>Question</b>How often does a state at the bound fluctuate as far from it as the data?</p>

<div class="cols" style="--cols: minmax(0, 1.42fr) minmax(0, 1fr); gap: 26px; height:auto; margin-top:16px">
<NullCurves />
<div>
<div class="rp"><b>Curve: a state at the bound</b><p>fraction of pseudo-experiments beyond a distance</p><p>up to <LaTeX formula="5\times10^7" />, each with the full fit</p></div>
<div class="rp"><b>Point: the data</b><p><strong>significance</strong> from the tail fraction</p><p>dashed: extrapolation beyond the sample</p></div>
<div class="rp"><b>Faint lines: two other such states</b><p>consistent with the nominal one</p></div>
<div class="rp"><b>Thin grey line: Gaussian approximation</b><p>valid for the fixed-axis expressions</p><p>optimal CHSH: <LaTeX formula="5.8\sigma" /> instead of <LaTeX formula="5.2\sigma" /></p></div>
</div>
</div>

<p class="rline" style="margin-top:16px">95% ranges of the significance from pseudo-experiments: 4.89–5.31 (mean of the first two), 5.04–5.40 (optimal CHSH)</p>

<!--
Since the claim rests on these significances, here is how they are obtained.

For each test we place the state exactly at the bound: a state that is just separable, or just local. We generate simulated experiments from it, with the statistical fluctuations of our sample and with the systematic uncertainties varied. Each one is refitted, with a linearised step that we validated against the full fit. The curves show the fraction of these experiments that land at least as far from the bound as the horizontal axis says. The point is where the data are.

For the witness, on the left, twenty thousand experiments are enough to see that the data are far outside.

For the two fixed-axis expressions, the curves follow the thin grey line, the Gaussian expectation, as they should for linear quantities.

On the right, the best-axes CHSH. The curve lies clearly above the Gaussian line. This is the effect of the maximisation that I described. Had we used the Gaussian formula, we would quote 5.8 sigma. The correct number is 5.2.

At five sigma one is counting single events: five out of fifty million for CHSH, four out of twenty million for the mean. The ranges on the slide are the statistical uncertainty of those counts.
-->
