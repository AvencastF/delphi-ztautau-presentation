---
layout: model
clicks: 2
---

# Validation: signal injection and pulls

::stage::

<p class="q"><b>Question</b>Does the fit recover a spin state different from the Standard Model, with correct uncertainties?</p>

<div class="cols" style="--cols: minmax(0, 1.05fr) minmax(0, 1fr); gap: 20px; height:auto">
<figure class="plot"><img src="/figures/validation_3_linearity.png" alt="Fitted against injected values of the coefficients"></figure>
<div>

- **Signal injection**
  - a different spin state injected in the simulation
  - 57 states, 100 pseudo-experiments each, full fit

<v-clicks at="1">

- **Fitted against injected shift, per coefficient**
  - unbiased fit: slope 1, offset 0
  - correlations: 0.97 to 1.05; polarisations: 0.88 to 1.03

</v-clicks>

</div>
</div>

<div class="pl" v-click="2">
<p><b>Pulls</b><span>(fitted − true) / quoted uncertainty, in 2000 pseudo-experiments; mean axis <LaTeX formula="\pm1\sigma" /></span><em>widths 0.99 to 1.03: the quoted uncertainties are correct</em></p>
<PullStrip />
</div>

<!--
The second validation is for the fit itself, and I should explain what it asks, because the method is not common outside experiment. Two questions: if the true spin state were not the Standard Model one, would we measure it? And are the uncertainties we quote correct?

For the first, we inject a signal. We take the simulation and reweight it to a different spin state, generate pseudo-experiments from it, that is, simulated data sets with the statistics of the real data, and run the complete fit on each. Fifty-seven injected states, one hundred pseudo-experiments each.

[click] Each panel is one of the fifteen coefficients. Horizontally the shift we injected, vertically the shift the fit returned, in units of the uncertainty. An unbiased fit gives the diagonal: slope one, offset zero. For the nine correlations the slopes are between 0.97 and 1.05, for the polarisations between 0.88 and 1.03. C_kk can only be shifted by 0.2 sigma by reweighting, so its slope is not constrained.

[click] For the second question, the pull. In 2000 pseudo-experiments, for every coefficient, we take the fitted value minus the true value, divided by the uncertainty the fit quotes. If the uncertainties are right, the pulls have width one; if there is no bias, mean zero. The lower row is the width: between 0.99 and 1.03 for all fifteen. So the quoted uncertainties are correct; the sixteen draws per event do not make them too small. The upper row is the mean: compatible with zero, except the two longitudinal polarisations, shifted by 0.15 to 0.18 of their uncertainty. This is documented and not subtracted.

For the derived quantities: the steering quantity has a pull mean of +0.21, as expected for a norm; the others are compatible with zero.
-->

<style>
.q { margin:0 0 10px; padding:7px 16px; font-size:16px; white-space:nowrap; color:var(--ink); background:color-mix(in srgb, var(--model-accent) 9%, transparent); border-left:3px solid var(--model-accent); }
.q b { margin-right:12px; font-size:11.5px; letter-spacing:.07em; text-transform:uppercase; color:var(--model-accent); }
.cols ul > li { font-size:16px; margin-bottom:10px; white-space:nowrap; }
.cols ul ul { margin-top:2px; }
.cols ul ul > li { font-size:13.6px; line-height:1.55; margin-bottom:0; white-space:nowrap; }
.cols figure.plot { margin:0; } .cols figure.plot img { max-height:246px; width:auto; max-width:100%; display:block; margin:0 auto; }
.pl { margin-top:8px; }
.pl > p { display:flex; align-items:baseline; gap:12px; margin:0 0 2px; white-space:nowrap; font-size:13.4px; color:var(--model-fg); }
.pl > p b { font-size:16px; color:var(--model-accent); } .pl > p em { margin-left:auto; font-style:normal; font-weight:700; color:var(--ink); }
</style>
