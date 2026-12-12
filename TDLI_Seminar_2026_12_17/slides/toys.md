---
layout: model
clicks: 2
---

# Check 2: is the fit unbiased?

::stage::

<div class="cols" style="--cols: minmax(0, 1.5fr) minmax(0, 1fr); gap: 24px">
<figure class="plot"><img src="/figures/validation_3_linearity.png" alt="Fitted against injected values of the coefficients"></figure>
<div>

- **Inject a different spin state**
  - 57 states, by reweighting the simulation
  - each fitted on 100 pseudo-experiments

<v-clicks>

- **The fit returns what was injected**
  - correlations: slopes 0.97 to 1.05
  - polarisations: slopes 0.88 to 1.03
- **The quoted uncertainties are right**
  - 2000 pseudo-experiments
  - spread over quoted uncertainty: 0.96 to 1.04

</v-clicks>

</div>
</div>

<!--
The second check is on the fit itself. If the true state were different from the Standard Model, would we measure it?

We take the simulation, reweight it to a different spin state, generate pseudo-experiments from it, and run the complete fit. Fifty-seven injected states, one hundred fits each. Each panel is one coefficient: fitted value against injected value, in units of the uncertainty.

[click] The points lie on the diagonal. For the nine correlations the slopes are between 0.97 and 1.05. For the polarisations between 0.88 and 1.03; the longitudinal polarisation of one tau is low, and has a small offset, which is documented and small against its uncertainty. C_kk can only be moved a little by reweighting, so its slope is not constrained.

[click] And the uncertainties. In 2000 pseudo-experiments the spread of the fitted values, divided by the uncertainty the fit quotes, is between 0.96 and 1.04 for all quantities. So the uncertainties are neither too small nor too large.

This tests the fit and the models, given the simulation. Whether the simulation is right is the job of the calibration factors and the systematic uncertainties.
-->

<style>
.cols ul > li { font-size:17.5px; margin-bottom:10px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:14.8px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
</style>
