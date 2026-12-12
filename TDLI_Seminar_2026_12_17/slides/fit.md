---
layout: model
clicks: 4
---

# The fit: which spin state describes the data?

::stage::

<ForwardFold :step="$clicks" />

<div class="two" v-click="4">
<div class="k"><b>An example</b><p>a trial shift of +0.10 in <LaTeX formula="C_{nn}" /></p><p>a decay with <LaTeX formula="v_n^+v_n^-=0.30" /> gets the weight 1.025</p></div>
<div class="k a"><b>The models are never asked for the spin</b><p>the spin enters only through the true decays of the simulation</p><p>the models only say in which bin an event is reconstructed</p></div>
</div>

<!--
Now the fit. I want to be precise here, because this is the step that turns a machine-learning output into a measurement.

The question is: which spin state of the tau pair describes the data? We answer it by forward folding. We do not correct the data. We change the simulation until it looks like the data.

Start with a trial state: the fifteen coefficients, written as the reference values of the generator plus a shift.

[click] For that trial state every simulated event gets a weight. The weight is computed at generator level, with the true analyser vectors of the two taus, which the generator stores. The distribution is linear in the coefficients, so the weight is one plus the shift projected on that event.

[click] The reweighted events are then counted in the reconstructed bins: fifteen angular distributions, ten bins each, in the sixteen decay classes, plus the control regions. About 2600 bins. The bin an event falls into comes from the reconstruction: the classifier gives the class, the neutrino model gives the angles.

[click] The prediction is compared with the data by least squares. One covariance matrix covers all bins. It has to, because each event is drawn sixteen times by the neutrino model and fills several bins; the covariance counts it as one event. Then the shift is changed until the prediction fits.

[click] An example. Try C_nn larger by 0.10. A simulated decay whose true analysers have a product of 0.30 along n gets the weight 1.025. Decays with the opposite sign are weighted down.

And the point I want you to keep. The models are never asked what the spin state is. The spin enters only through the true decays in the simulation. The models decide in which bin an event is reconstructed, for data and for simulation alike. If the reconstruction smears an angle, it smears it in both.
-->

<style>
.two { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.25fr); gap:16px; margin-top:34px; }
.two .k { padding:14px 18px; background:var(--model-panel); border-left:3px solid var(--task-cls); }
.two .k.a { border-left-color:var(--model-accent); }
.two b { display:block; font-size:18px; color:var(--task-cls); white-space:nowrap; } .two .a b { color:var(--model-accent); }
.two p { margin:3px 0 0; font-size:14.6px; line-height:1.5; color:var(--model-fg); white-space:nowrap; }
</style>
