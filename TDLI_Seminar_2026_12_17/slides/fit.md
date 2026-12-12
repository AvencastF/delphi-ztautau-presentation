---
layout: model
clicks: 3
---

# One fit for everything

::subtitle::

The 15 coefficients, the calibration of the simulation and the systematic uncertainties, determined together

::stage::

<div class="cols top" style="--cols: 1.05fr 1fr; gap: 34px">
<div>

<div class="eq"><LaTeX block formula="N_{\text{bin}}(\mathbf B,C)=N^{(0)}_{\text{bin}}+\sum_{a=1}^{15}c_a\,N^{(a)}_{\text{bin}}" /></div>

<v-clicks>

- **Linear in the coefficients**
  - the decay distribution is linear in <LaTeX formula="\mathbf B^\pm" /> and <LaTeX formula="C" />
  - 15 templates from one simulated sample
- **Free factors, no priors**
  - yields, migrations between classes, <LaTeX formula="\pi^0" /> reconstruction
  - fixed by the data, with control samples in the same fit
- **28 sources of systematic uncertainty**
  - detector calibration, identification, decay modelling, backgrounds

</v-clicks>

</div>
<div>

## Does the fit describe the data?

<div class="tiles" style="--n: 2; margin-top:4px">
<div><b>2556</b><strong><LaTeX formula="\chi^2" /> for about 2600 bins</strong></div>
<div><b>0.78</b><strong>goodness-of-fit probability</strong><span>from pseudo-experiments</span></div>
</div>

- **Validated on pseudo-experiments**
  - spread of the results over quoted uncertainty: 0.96–1.04
  - injected correlations recovered: slopes 0.97–1.05

</div>
</div>

<!--
The fit. The prediction for the number of events in each bin of the decay angles is linear in the fifteen coefficients. That is because the decay distribution itself is linear in the polarisations and the correlations: the formula with one plus kappa P cosine theta, for two taus. So from one simulated sample we build fifteen templates, and the fit finds the fifteen coefficients that multiply them.

[click] Linearity is a real advantage. There is one minimum, the uncertainties are well behaved, and nothing constrains the answer to look like a physical state. The fit measures; it does not assume.

[click] The simulation is not perfect, so it has free factors: overall yields, the rates at which one decay is mistaken for another, the efficiency of reconstructing the neutral pion. These factors have no prior. They are determined by the data, with the help of control samples, in the same fit.

[click] And there are twenty-eight sources of systematic uncertainty, each a parameter of the fit: detector calibrations, particle identification, the modelling of tau decays, the backgrounds.

Does it describe the data? The chi-square is 2556 for about 2600 bins. The goodness-of-fit probability, from pseudo-experiments, is 0.78.

We also validated the fit itself on thousands of pseudo-experiments: the spread of the fitted values agrees with the quoted uncertainties within four per cent, and when a non-standard value is injected, the fit returns it.
-->
