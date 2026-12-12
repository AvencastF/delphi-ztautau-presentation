---
layout: model
clicks: 2
---

# Validation: pulls

::stage::

<p class="q"><b>Question</b>Are the uncertainties quoted by the fit correct?</p>

<div class="cols" style="--cols: minmax(0, 1fr) minmax(0, 1.12fr); gap: 22px; height:auto">
<figure class="plot"><img src="/figures/validation_2_pulls.png" alt="Pull distributions, means and widths from pseudo-experiments"></figure>
<div>

- **Pseudo-experiment**
  - a simulated data set with the statistics of the data
  - 2000 of them, each with the full fit
- **Pull = (fitted − true) / quoted uncertainty**
  - correct uncertainties: width 1
  - no bias: mean 0

<v-clicks>

- **Widths: 0.96 to 1.04**
  - the quoted uncertainties are correct within 4%
- **Means: compatible with 0, two exceptions**
  - longitudinal polarisations: +0.15 to +0.17
  - steering: +0.21; not subtracted

</v-clicks>

</div>
</div>

<!--
The third validation is about the uncertainties. The fit quotes an uncertainty for every quantity. Is it the right one? This matters here more than usual, because each event enters sixteen times.

The method is the pull. We generate 2000 pseudo-experiments: simulated data sets with the statistics of the real data, each with its own fluctuations. On each we run the full fit. For every quantity the pull is the fitted value minus the true value, divided by the uncertainty the fit quotes. If the uncertainties are right, the pulls follow a Gaussian of width one. If there is no bias, its mean is zero.

The figure shows, for each quantity, the distribution of the pulls on the left, and its mean and width on the right.

[click] The widths are between 0.96 and 1.04. So the quoted uncertainties are correct within four percent; the sixteen draws per event do not make them too small.

[click] The means are compatible with zero, with two exceptions that we document. The longitudinal polarisations are shifted by 0.15 to 0.17 of their uncertainty. And the steering quantity by 0.21: it is a norm, and a norm is biased upwards by the noise of its components. Neither is subtracted; both are small against the uncertainty.
-->

<style>
.q { margin:0 0 14px; padding:8px 16px; font-size:16.5px; white-space:nowrap; color:var(--ink); background:color-mix(in srgb, var(--model-accent) 9%, transparent); border-left:3px solid var(--model-accent); }
.q b { margin-right:12px; font-size:11.5px; letter-spacing:.07em; text-transform:uppercase; color:var(--model-accent); }
.cols ul > li { font-size:16.5px; margin-bottom:8px; white-space:nowrap; }
.cols ul ul { margin-top:2px; }
.cols ul ul > li { font-size:14.2px; line-height:1.52; margin-bottom:0; white-space:nowrap; }
.cols figure.plot img { max-height:372px; width:auto; max-width:100%; display:block; margin:0 auto; }
</style>
