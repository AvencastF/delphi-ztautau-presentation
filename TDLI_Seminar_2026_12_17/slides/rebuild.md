---
layout: model
clicks: 3
---

# Analysing a thirty-year-old experiment

::subtitle::

Open data are not analysis-ready data: what we rebuilt before any physics

::stage::

<Chain :step="$clicks" :steps="[
  { t: 'The archive', tone: 'data', l: ['2.2 million events in the leptonic stream, 1992–1995, 132 pb⁻¹', 'the original reconstruction software, kept running in containers'] },
  { t: 'Our own simulation', tone: 'sim', l: ['16 million generated τ pairs with full spin correlations (KKMC, TAUOLA)', 'backgrounds: electron pairs, muon pairs, two-photon events', 'DELPHI’s detector simulation, year by year'] },
  { t: 'A modern data format', tone: 'data', l: ['data and simulation converted to EDM4hep', 'generator-level spin information kept for every simulated event'] },
  { t: 'Calibration, again', tone: 'fit', l: ['momentum scale and resolution, photon energies, particle identification', 'measured again on control samples in data', 'each correction with an uncertainty that enters the fit'] },
]" />

<p class="note" style="margin-top:16px">Simulation, reconstruction and fits run at NERSC.</p>

<!--
I want to spend one slide on something that takes most of the time in such a project and never appears in the result. Open data are not analysis-ready data.

[click] What the archive gives is the recorded events, in the formats of the 1990s, and the original software. About 2.2 million events in what DELPHI called the leptonic stream. The software is Fortran of that period. It runs today inside containers.

[click] What it does not give is the simulation one needs. So we produced our own: sixteen million generated tau pairs, with a generator that includes the full spin correlations, passed through DELPHI's own detector simulation for each year. And the backgrounds: electron pairs, muon pairs, two-photon collisions. Half of the simulated sample trains the models and the other half builds the templates of the fit, so the two never overlap; the templates have about fifty times the data.

[click] Then everything is converted to a modern format, so that modern tools can read it, keeping for each simulated event the true spin information that we will need in the fit.

[click] And the detector has to be calibrated again. Momentum scale, photon energies, particle identification. The collaboration did this in the 1990s, but the constants are tied to their analysis code. We measure the corrections again on the data themselves, in control samples where the answer is known. Each correction comes with an uncertainty, and every one of those uncertainties goes into the final fit.

The calibration constants are the work of my colleague Chen-Hua Hsu. The data are the DELPHI archive, preserved as CERN open data; the analysis is ours alone, not the collaboration's. Only after all this does the physics start.
-->
