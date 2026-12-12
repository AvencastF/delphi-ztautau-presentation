---
layout: model
clicks: 2
---

# The simulated samples

::stage::

<div class="cols" style="--cols: minmax(0, 1.3fr) minmax(0, 1fr); gap: 22px">
<div>
<SampleTable :step="$clicks" />
<div class="take">Half of the <LaTeX formula="\tau" /> sample trains the models, half builds the fit templates.</div>
</div>
<div>

- **The generators LEP used**
  - KKMC: the successor of KORALZ
  - TAUOLA: <LaTeX formula="\tau" /> decays with the full spin
  - BHWIDE: wide-angle Bhabha scattering

<v-clicks>

- **Every process that passes the selection**
  - then DELSIM and the DELPHI reconstruction
  - for each year and each energy
- **A second signal generator**
  - Pythia 8, with and without spin correlations
  - does the result depend on the simulated spin?

</v-clicks>

</div>
</div>

<!--
These are the samples we simulated, and why.

The signal is generated with KKMC, with TAUOLA for the tau decays and PHOTOS for the radiation in the decay. This is the chain the LEP experiments used; KKMC is the successor of KORALZ. It has the photon and the Z with their interference, initial- and final-state radiation, and the spin correlations of the pair through the decays. Sixteen million tau pairs: 94 times the data. A second sample has both taus decaying to a pion, the rarest and most sensitive channel, a thousand times the data.

[click] The backgrounds are every process that can pass the selection: muon pairs with KKMC, Bhabha scattering with BHWIDE, hadronic Z decays and two-photon events with Pythia 8. All of them go through the DELPHI detector simulation and reconstruction, for each year and energy point. The Bhabha number is the smallest ratio that matters: five times the data.

[click] And there is a second signal generator. We produced tau pairs with Pythia 8 twice: once with Standard Model spin correlations and once with the correlations switched off. I will use them later for one question: does the neutrino model learn the spin correlations from its training sample? The answer comes in the measurement part.

Why KKMC for the nominal: Pythia 8 follows the Z-only calculation, KKMC the photon-plus-Z one with its energy dependence; and KKMC describes the hard radiation in muon pairs that makes them look like tau pairs.

About ninety percent of the generated events are simulated. Half trains the networks, half builds the templates, so the effective ratio for the fit is half the value shown.
-->

<style>
.cols ul > li { font-size:17.5px; margin-bottom:10px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:14.8px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
.take { margin-top:10px; padding:8px 14px; font-size:15px; white-space:nowrap; color:var(--model-fg); background:var(--model-panel); border-left:3px solid var(--model-accent); }
</style>
