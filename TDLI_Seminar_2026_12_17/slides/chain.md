---
layout: model
clicks: 4
---

# From the events to the spin density matrix

::stage::

<MeasureChain :step="$clicks" />

<div class="take" v-click="4"><b>The models sort and reconstruct. The fit measures.</b> Data and simulation pass through the same models.</div>

<!--
Here is the whole measurement in four steps.

Select. A tau pair at LEP is a very characteristic event: two narrow, back-to-back groups of particles, with missing energy. We use the decays with one charged particle on each side. We keep events where the taus are at large angle to the beam, where the transverse correlations are strong and the detector is best. About 38,000 events enter the fit; 30,000 of them are in the sixteen classes that measure the spin, and the rest are control samples.

[click] Classify, with the first model. Sixteen classes of decay pairs, and the control sample.

[click] Infer the neutrinos, with the second model. Sixteen solutions per event, and for each the directions of the spin analysers in the two tau rest frames.

[click] And fit. This step is where machine learning ends and measurement begins, and it answers the question you may have at this point: how can one trust a neural network to deliver a quantum state?

We do not take the model's output as the truth. The angles it gives are smeared. The classes are mixtures. What we do is the following. In the simulation we know the true spin configuration of every event, so we can reweight the simulated sample to any values of the fifteen coefficients. The simulated events are passed through exactly the same models as the data. We then find the fifteen coefficients for which the reweighted simulation matches the data, in bins of the reconstructed angles.

So if the model smears an angle, it smears it in the same way in simulation, and the fit accounts for it. A worse model would give a larger uncertainty, not a wrong answer, as long as the simulation describes the detector. And whether the simulation describes the detector is what the systematic uncertainties are for.
-->

<style>
.take { margin-top:22px; padding:13px 18px; font-size:18px; white-space:nowrap; color:var(--model-fg); background:var(--model-panel); border-left:3px solid var(--model-accent); }
.take b { color:var(--model-accent); }
</style>
