---
layout: model
clicks: 4
---

# Does the model put the answer in?

::subtitle::

The neutrino model is trained on simulation with Standard Model spin correlations

::stage::

<div class="cols top" style="--cols: 1.08fr 1fr; gap: 34px">
<div>

<v-clicks>

- **The concern**: a learned prior
  - the model could pull every event towards the state it was trained on
- **The test**: train it on a world without spin correlations
  - same recipe, a simulated sample with the correlations *switched off*
  - apply it to the nominal sample and repeat the fit
- **The outcome**: the same expected precision on all 15 coefficients
  - the sensitivity comes from the event, not from the training sample
- **And the fit returns what is injected**
  - slopes compatible with 1 for the correlations (backup)

</v-clicks>

</div>
<div>

| Neutrino model trained on | <LaTeX formula="\sigma(C_{nn})" /> | <LaTeX formula="\sigma(C_{rr})" /> | <LaTeX formula="\sigma(C_{kk})" /> |
|---|---|---|---|
| Standard Model, nominal generator | 0.053 | 0.057 | 0.054 |
| Standard Model, second generator | 0.053 | 0.057 | 0.054 |
| **Spin correlations off** | 0.053 | 0.057 | 0.055 |

<p class="note">Expected uncertainties, fit to simulation. Generators: KKMC (nominal), Pythia 8.<br><b>And by construction</b>: the fit compares data with simulation passed through the same model, so a prior acts on both.</p>

</div>
</div>

<style>
tr:nth-child(1) td:first-child, tr:nth-child(2) td:first-child { font-weight:500 !important; color:var(--model-fg) !important; }
</style>

<!--
Here is the question that a careful listener should ask. The neutrino model was trained on simulated events that contain the Standard Model spin correlations. Could it have learned them? Could it be producing neutrinos that make every event look like the Standard Model, so that we measure our own assumption?

[click] There are two answers. The first is structural, and I gave it on the previous slide: the fit compares data and simulation after the same model, so a bias of the model acts on both sides. But that argument is only as good as the simulation, so we also tested it directly.

[click] We retrained the neutrino model, with the same recipe, on a simulated sample in which the spin correlations are switched off. A world where the two taus do not know about each other. Then we used that model in the analysis of the nominal sample.

[click] The result is in the table. The expected uncertainties on the correlation coefficients are the same within 0.001, whether the neutrino model was trained with Standard Model correlations, with a second generator, or with no correlations at all.

So the sensitivity is taken from each event, from its kinematics, and not from a prior learned in training. This is the consequence of choosing inputs that are insensitive to the spin state.

[click] Equal precision is not yet absence of bias. For that there is a separate test: we inject non-standard values of the coefficients into simulated experiments and check that the fit returns them. It does: for the correlations the slopes are compatible with one. The longitudinal polarisation shows a small bias, which is documented in the backup and does not enter the quantum-information quantities. That test is done by reweighting the simulation, so in the end it relies on the simulation describing the detector and the decays, which is what the systematic uncertainties cover.
-->
