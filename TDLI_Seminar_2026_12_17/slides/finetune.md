---
layout: model
clicks: 2
---

# Fine-tuned to DELPHI: two tasks

::subtitle::

From LHC proton collisions at 13 TeV to LEP electron–positron collisions at 91 GeV

::stage::

<div class="cols top" style="--cols: 1fr 1fr; gap: 36px; height:auto">
<div v-click="1">

## 1 · Which decays? <span class="tag">classification</span>

- **16 classes of <LaTeX formula="\tau" /> pairs**
  - <LaTeX formula="e,\ \mu,\ \pi,\ \rho" /> on each side
- **Inputs**: tracks, photons, and detector identification
  - energy loss in the gas, calorimeter showers, muon hits
- **Uncertain events** go to a control sample
  - they constrain the simulation; they do not enter the spin measurement

</div>
<div v-click="2">

## 2 · Where did the neutrinos go? <span class="tag">generation</span>

- **A diffusion model**, conditioned on the visible particles and the decay class
- **16 samples per event**
  - each one a complete event: two <LaTeX formula="\tau" /> momenta, two rest frames
  - each enters the measurement with weight 1/16
- **Inputs chosen to be insensitive to the spin state**

</div>
</div>

<p class="note" style="margin-top:22px; font-size:15px"><b>Both are trained on simulation only</b>: one half of the simulated events trains the models, the other half builds the fit templates. The data are never used to train.</p>

<style>
h2 .tag, h2 span.tag { display:inline-block !important; height:auto !important; line-height:1.5 !important; padding-top:0 !important; padding-bottom:0 !important; font-size:10.5px !important; padding:0 5px !important; min-width:0 !important; vertical-align:middle; letter-spacing:.05em; }
</style>

<!--
For the tau measurement the pretrained model is fine-tuned for two tasks. The change of domain is large: from proton collisions at 13 TeV in the ATLAS and CMS detectors, to electron-positron collisions at 91 GeV in DELPHI. Different energy by a factor of a hundred, different detector, different particles.

[click] The first task is classification. For each event: which decay happened on each side? Electron, muon, pion or rho, on the plus side and on the minus side: sixteen classes. This matters, because the analysing power depends on the decay. Mistaking a rho for a pion dilutes the measurement. The inputs are the tracks and photons, plus what the detector says about particle identity: the energy loss of the track in the gas of the tracking chamber, the shape of calorimeter showers, hits in the muon chambers.

Events where the classifier is not confident are not thrown away. They form a control sample that helps to constrain the simulation. They do not enter the spin measurement.

[click] The second task is the neutrinos. This is a diffusion model: the same family of generative models that makes images, here generating neutrino momenta. It is conditioned on the visible particles and on the decay class. For each event we draw sixteen samples. Each sample is a complete hypothesis for the event: with the neutrinos added, we have the two tau momenta, hence two rest frames, hence all the angles. Each of the sixteen enters the analysis with weight one sixteenth.

One design choice is important for what follows. The inputs of the neutrino model were chosen so that they depend as little as possible on the spin state itself. I will show the test of this.

And a general point: both models are trained on simulation only, on one half of the simulated events. The other half is kept for the fit. The data are never used for training.
-->
