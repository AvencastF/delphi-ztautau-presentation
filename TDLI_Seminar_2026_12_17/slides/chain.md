---
layout: model
clicks: 3
---

# The measurement in four steps

::subtitle::

The model proposes; the fit decides, and carries the uncertainties

::stage::

<Chain :step="$clicks" :steps="[
  { t: 'Select', tone: 'data', l: ['one charged particle on each side, back to back', 'τ at large angle to the beam, |cos Θ| < 0.59', '38,000 events enter the fit, 30,000 of them in the 16 spin classes'] },
  { t: 'Classify', tone: 'ml', l: ['16 classes of decay pairs', 'low-confidence events: control sample'] },
  { t: 'Infer the neutrinos', tone: 'ml', l: ['16 sampled solutions per event', 'spin-analyser directions in the two τ rest frames'] },
  { t: 'Fit', tone: 'fit', l: ['simulation reweighted as a function of the 15 coefficients', 'compared with data in bins of the decay angles', 'calibration factors and systematic uncertainties fitted together'] },
]" />

<p class="note why" style="margin-top:18px" v-click="3"><b>Why a fit, and not the model’s output directly</b>: the reconstructed angles are smeared and the classes are mixtures. The simulation, passed through the same model, tells how each true state appears after reconstruction. Whatever the model does to the data, it does to the simulation.</p>

<style>
.why { font-size:16.5px !important; line-height:1.4 !important; color:var(--model-fg) !important; padding:9px 14px; border-left:3px solid var(--model-accent); background:var(--model-panel); }
</style>

<!--
Here is the whole measurement in four steps.

Select. A tau pair at LEP is a very characteristic event: two narrow, back-to-back groups of particles, with missing energy. We use the decays with one charged particle on each side. We keep events where the taus are at large angle to the beam, where the transverse correlations are strong and the detector is best. About 38,000 events enter the fit; 30,000 of them are in the sixteen classes that measure the spin, and the rest are control samples.

[click] Classify, with the first model. Sixteen classes of decay pairs, and the control sample.

[click] Infer the neutrinos, with the second model. Sixteen solutions per event, and for each the directions of the spin analysers in the two tau rest frames.

[click] And fit. This step is where machine learning ends and measurement begins, and it answers the question you may have at this point: how can one trust a neural network to deliver a quantum state?

We do not take the model's output as the truth. The angles it gives are smeared. The classes are mixtures. What we do is the following. In the simulation we know the true spin configuration of every event, so we can reweight the simulated sample to any values of the fifteen coefficients. The simulated events are passed through exactly the same models as the data. We then find the fifteen coefficients for which the reweighted simulation matches the data, in bins of the reconstructed angles.

So if the model smears an angle, it smears it in the same way in simulation, and the fit accounts for it. A worse model would give a larger uncertainty, not a wrong answer, as long as the simulation describes the detector. And whether the simulation describes the detector is what the systematic uncertainties are for.
-->
