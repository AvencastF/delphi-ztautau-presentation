---
layout: model
clicks: 3
---

# Validation: the spin state of the training sample

::stage::

<SpinPriorTest :step="$clicks" />

<div class="three" v-click="3">
<div class="k"><b>Same expected precision</b><p>all 15 coefficients within 0.001</p><p>entanglement witness: <LaTeX formula="15.6\sigma" /> and <LaTeX formula="15.7\sigma" /></p></div>
<div class="k"><b>The sensitivity is in the event</b><p>kinematics and decay lengths</p><p>not the spin state of the training sample</p></div>
<div class="k"><b>Inputs chosen for this</b><p>no spin-sensitive input to the model</p><p>templates built with the same model</p></div>
</div>

<!--
The first validation. The neutrino model is trained on simulation with Standard Model spin correlations. Could it have learned those correlations, and return them for every event, whatever the data contain?

The test is to train it on something else. Three trainings with the same recipe. The nominal one, on KKMC. A second one on Pythia 8 with Standard Model spin correlations: this isolates the effect of the generator.

[click] And a third one on Pythia 8 with the spin correlations switched off. In that sample the correlation C_nn is zero instead of 0.77. A model trained on it has never seen a spin correlation.

[click] Each model is then applied to the nominal simulation, and the complete fit is repeated. The expected uncertainties are the same: 0.053 on C_nn, 0.057 on C_rr, 0.054 or 0.055 on C_kk.

[click] This holds for all fifteen coefficients, within 0.001, and for the entanglement witness: 15.6 standard deviations with the spin-off training, 15.7 with the nominal one. So the sensitivity comes from the event itself, the kinematics and the decay lengths, and not from the spin state of the training sample. This is by design: the inputs of the neutrino model were chosen to be insensitive to the spin, and the templates of the fit are built with the same model as the data.

This is a statement about expected precision, on simulation. The central values are identical by construction in such a fit; the corresponding test on central values is the injection test on the next slide.
-->

<style>
.three { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:14px; margin-top:30px; }
.three .k { min-width:0; overflow:hidden; padding:13px 14px 14px; background:var(--model-panel); border-left:3px solid var(--model-accent); }
.three b { display:block; font-size:18px; color:var(--model-accent); white-space:nowrap; }
.three p { margin:3px 0 0; font-size:14px; line-height:1.45; color:var(--model-fg); white-space:nowrap; }
</style>
