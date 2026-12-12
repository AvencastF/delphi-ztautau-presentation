---
layout: model
clicks: 3
---

# The reanalysis

::stage::

<div class="steps">
<div class="row data"><span class="n">1</span><h3>The archive</h3><div class="pts"><p>2.2 million events in the leptonic stream, 1992–1995</p><p>the original reconstruction software, running in containers</p></div></div>
<div class="row sim" v-click="1"><span class="n">2</span><h3>Simulation</h3><div class="pts"><p>16 million <LaTeX formula="\tau" /> pairs with spin correlations (KKMC, TAUOLA)</p><p>backgrounds: electron pairs, muon pairs, two-photon events</p><p>the DELPHI detector simulation, year by year</p></div></div>
<div class="row data" v-click="2"><span class="n">3</span><h3>Data format</h3><div class="pts"><p>data and simulation converted to EDM4hep</p><p>generator spin information kept for every simulated event</p><p class="ref">first used in <a href="https://arxiv.org/abs/2611.35115">arXiv:2611.35115</a> and <a href="https://arxiv.org/abs/2611.35105">arXiv:2611.35105</a></p></div></div>
<div class="row fit" v-click="3"><span class="n">4</span><h3>Calibration</h3><div class="pts"><p>all calibrations redone by us, on control samples in data</p><p>momentum, photon energy, particle identification</p><p>needed to use detector-level quantities as inputs to the model</p><p>each correction has an uncertainty that enters the fit</p></div></div>
</div>

<p class="note" style="margin-top:12px; white-space:nowrap">Open data are not analysis-ready data. Simulation, reconstruction and fits run at NERSC.</p>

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
.steps { display:flex; flex-direction:column; gap:11px; }
.row { display:grid; grid-template-columns:34px 190px minmax(0, 1fr); align-items:center; padding:10px 18px; border-radius:8px; background:var(--model-panel); border-left:4px solid var(--ink); }
.row.sim { border-left-color:var(--task-seg, #2e8b6f); } .row.fit { border-left-color:var(--model-accent); }
.row .n { font-size:15px; font-weight:700; color:var(--model-muted); }
.row h3 { margin:0; font-size:21px; font-weight:700; letter-spacing:-.015em; white-space:nowrap; color:var(--ink); }
.row p.ref, .row p.ref a { font-size:13.5px; font-style:italic; color:var(--blue); text-decoration:none; border-bottom:0; }
.row p { margin:0; font-size:16px; line-height:1.5; white-space:nowrap; color:var(--model-fg); }
</style>
