---
layout: model
---

# Significance from pseudo-experiments <span class="prelim">preliminary</span>

::subtitle::

Up to 5 × 10⁷ simulated experiments at the bound, each refitted, systematic uncertainties included

::stage::

<div class="cols" style="--cols: 1.75fr 1fr; gap: 26px">
<figure class="plot"><img src="/figures/validation_4_null.png" alt="Null distributions of the test statistics for the witness, two fixed-axis expressions and the optimal CHSH"></figure>
<div>

- **Curve**: how often a state *at the bound* fluctuates this far
- **Point**: the data
- **Faint lines**: two ways of placing a state on the bound; they agree
- **Thin grey line**: the Gaussian approximation
  - good for the fixed-axis expressions
  - too optimistic for the best-axes CHSH: <LaTeX formula="5.8\sigma" /> would be quoted instead of <LaTeX formula="5.2\sigma" />

<p class="note"><LaTeX formula="\sqrt q" />: distance of the data from the bound, in the fit’s own units. Ranges at 95%: <LaTeX formula="5.07^{+0.24}_{-0.18}" /> (mean, 4 toys), <LaTeX formula="5.20^{+0.20}_{-0.16}" /> (CHSH, 5 toys).</p>

</div>
</div>

<!--
Since the claim rests on these significances, here is how they are obtained.

For each test we place the state exactly at the bound: a state that is just separable, or just local. We generate simulated experiments from it, with the statistical fluctuations of our sample and with the systematic uncertainties varied. Each one is refitted, with a linearised step that we validated against the full fit. The curves show the fraction of these experiments that land at least as far from the bound as the horizontal axis says. The point is where the data are.

For the witness, on the left, twenty thousand experiments are enough to see that the data are far outside.

For the two fixed-axis expressions, the curves follow the thin grey line, the Gaussian expectation, as they should for linear quantities.

On the right, the best-axes CHSH. The curve lies clearly above the Gaussian line. This is the effect of the maximisation that I described. Had we used the Gaussian formula, we would quote 5.8 sigma. The correct number is 5.2.

At five sigma one is counting single events: five out of fifty million for CHSH, four out of twenty million for the mean. The ranges on the slide are the statistical uncertainty of those counts.
-->
