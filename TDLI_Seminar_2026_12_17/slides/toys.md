---
layout: model
clicks: 2
---

# Validation: signal injection

::stage::

<p class="q"><b>Question</b>If the true spin state differed from the Standard Model, would the fit measure it?</p>

<div class="cols" style="--cols: minmax(0, 1.42fr) minmax(0, 1fr); gap: 22px; height:auto">
<figure class="plot"><img src="/figures/validation_3_linearity.png" alt="Fitted against injected values of the coefficients"></figure>
<div>

- **Method**
  - inject a different spin state into the simulation
  - 57 states, 100 pseudo-experiments each
  - run the full fit on each

<v-clicks>

- **Each panel: one coefficient**
  - injected shift against fitted shift, in units of <LaTeX formula="\sigma" />
  - an unbiased fit: slope 1, offset 0
- **Result**
  - correlations: slopes 0.97 to 1.05
  - polarisations: slopes 0.88 to 1.03

</v-clicks>

</div>
</div>

<!--
The second validation is for the fit itself, and I should explain what it asks, because the method is not common outside experiment.

The question: if the true spin state were not the Standard Model one, would we measure it? A fit could in principle return the Standard Model whatever the data contain. To test that, we inject a signal. We take the simulation and reweight it to a different spin state, generate pseudo-experiments from it, that is, simulated data sets with the statistics of the real data, and run the complete fit on each. Fifty-seven injected states, one hundred pseudo-experiments each.

[click] Each panel is one of the fifteen coefficients. Horizontally the shift we injected, vertically the shift the fit returned, both in units of the uncertainty. If the fit is unbiased the points lie on the diagonal: slope one, offset zero.

[click] They do. For the nine correlations the slopes are between 0.97 and 1.05. For the polarisations between 0.88 and 1.03. The longitudinal polarisation of one tau is low by three standard deviations of the test, with a small offset; it is documented and small against the uncertainty of the measurement. C_kk can only be shifted by 0.2 sigma by reweighting, so its slope is not constrained.

The test is done by reweighting the simulation, so it tests the fit and the models, given the simulation. The simulation itself is covered by the scale factors and the systematic uncertainties.
-->

<style>
.q { margin:0 0 14px; padding:8px 16px; font-size:16.5px; white-space:nowrap; color:var(--ink); background:color-mix(in srgb, var(--model-accent) 9%, transparent); border-left:3px solid var(--model-accent); }
.q b { margin-right:12px; font-size:11.5px; letter-spacing:.07em; text-transform:uppercase; color:var(--model-accent); }
.cols ul > li { font-size:16.5px; margin-bottom:8px; white-space:nowrap; }
.cols ul ul { margin-top:2px; }
.cols ul ul > li { font-size:14.2px; line-height:1.52; margin-bottom:0; white-space:nowrap; }
.cols figure.plot img { max-height:372px; width:auto; max-width:100%; display:block; margin:0 auto; }
</style>
