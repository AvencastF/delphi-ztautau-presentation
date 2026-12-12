---
layout: model
clicks: 4
---

# From the events to the spin density matrix

::stage::

<MeasureChain :step="$clicks" />

<div class="two" v-click="4">
<div class="k"><b>16 draws are not 16 events</b><p>each draw has weight 1/16; the covariance is built per event</p><p>pseudo-experiments: spread / quoted uncertainty = 0.96 to 1.04</p></div>
<div class="k a"><b>The models reconstruct. The fit measures.</b><p>data and simulation pass through the same models</p><p>the spin state is fitted, not predicted</p></div>
</div>

<!--
Here is the whole measurement in four steps.

Select. A tau pair at LEP is a very characteristic event: two narrow, back-to-back groups of particles, with missing energy. We use the decays with one charged particle on each side. We keep events where the taus are at large angle to the beam, where the transverse correlations are strong and the detector is best. Of the 52,243 preselected events, 37,894 pass this angle cut and enter the fit; 30,000 of them are in the sixteen classes that measure the spin, and the rest are control samples.

[click] Classify, with the first model. Sixteen classes of decay pairs, and the control sample.

[click] Infer the neutrinos, with the second model. Sixteen solutions per event, and for each the directions of the spin analysers in the two tau rest frames.

The question I always get here: sixteen draws per event, does that not inflate the statistics? No. Each draw enters with weight one sixteenth, so an event still counts once in total. And the sixteen draws of one event are correlated, they fill neighbouring bins; the covariance matrix of the fit is built event by event and contains that correlation. The check is in the pseudo-experiments: the spread of the fitted values agrees with the uncertainty the fit quotes, within four percent.

[click] And fit. This step is where machine learning ends and measurement begins, and it answers the question you may have at this point: how can one trust a neural network to deliver a quantum state?

We do not take the model's output as the truth. The angles it gives are smeared. The classes are mixtures. What we do is the following. In the simulation we know the true spin configuration of every event, so we can reweight the simulated sample to any values of the fifteen coefficients. The simulated events are passed through exactly the same models as the data. We then find the fifteen coefficients for which the reweighted simulation matches the data, in bins of the reconstructed angles.

So if the model smears an angle, it smears it in the same way in simulation, and the fit accounts for it. A worse model would give a larger uncertainty, not a wrong answer, as long as the simulation describes the detector. And whether the simulation describes the detector is what the systematic uncertainties are for.
-->

<style>
.two { display:grid; grid-template-columns:minmax(0, 1.18fr) minmax(0, 1fr); gap:16px; margin-top:18px; }
.two .k { padding:10px 16px; background:var(--model-panel); border-left:3px solid var(--task-seg); }
.two .k.a { border-left-color:var(--model-accent); }
.two b { display:block; font-size:16.5px; color:var(--task-seg); white-space:nowrap; } .two .a b { color:var(--model-accent); }
.two p { margin:2px 0 0; font-size:13.6px; line-height:1.45; color:var(--model-fg); white-space:nowrap; }
</style>
