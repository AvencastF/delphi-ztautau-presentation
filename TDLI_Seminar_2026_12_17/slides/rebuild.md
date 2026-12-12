---
layout: model
clicks: 3
---

# The reanalysis

::stage::

<ReanalysisFlow :step="$clicks" />

<div class="take" v-click="3"><b>Open data are not analysis-ready data.</b> Each of the four steps had to be rebuilt before any physics.</div>

<!--
I want to spend one slide on something that takes most of the time in such a project and never appears in the result. Open data are not analysis-ready data.

[click] What the archive gives is the recorded events, in the formats of the 1990s, and the original software. About 2.2 million events in what DELPHI called the leptonic stream. The software is Fortran of that period. It runs today inside containers.

[click] What it does not give is the simulation one needs. So we produced our own: sixteen million generated tau pairs, with a generator that includes the full spin correlations, passed through DELPHI's own detector simulation for each year. And the backgrounds: electron pairs, muon pairs, two-photon collisions. Half of the simulated sample trains the models and the other half builds the templates of the fit, so the two never overlap; the templates have about fifty times the data.

[click] Then everything is converted to a modern format, so that modern tools can read it, keeping for each simulated event the true spin information that we will need in the fit.

The converted data format and the restored simulation chain are documented in two papers that came out this November, on the bottom flux in DELPHI open data; this analysis uses the same format.

[click] And the detector has to be calibrated again. Momentum scale, photon energies, particle identification. The collaboration did this in the 1990s, but the constants are tied to their analysis code. So we redid all the calibrations ourselves, on the data, in control samples where the answer is known. There is a second reason: the machine-learning model takes detector-level quantities as inputs, tracks, calorimeter clusters, identification variables, so these have to be described by the simulation at that level. Each correction comes with an uncertainty, and every one of those uncertainties goes into the final fit.

The calibration constants are the work of my colleague Chen-Hua Hsu. The data are the DELPHI archive, preserved as CERN open data; the analysis is ours alone, not the collaboration's. Only after all this does the physics start.
-->

<style>
.take { margin-top:22px; padding:13px 18px; font-size:18.5px; white-space:nowrap; color:var(--model-fg); background:var(--model-panel); border-left:3px solid var(--model-accent); }
.take b { color:var(--model-accent); }
</style>
