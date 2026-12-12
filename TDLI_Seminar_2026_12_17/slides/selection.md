---
layout: model
clicks: 1
---

# Event selection

::stage::

<div class="cols" style="--cols: minmax(0, 0.86fr) minmax(0, 1.14fr); gap: 24px">
<div>

- **Objects**
  - charged tracks with vertex-detector hits
  - away from the TPC sector boundaries
  - photons: the DELPHI photon definition
  - kept within 20° of the leading track
- **Events: two hemispheres**
  - one charged particle in each, opposite charge
  - leading tracks in the barrel
- **Vetoes against the backgrounds**
  - <LaTeX formula="e^+e^-,\ \mu^+\mu^-" />: momentum and energy too high
  - two-photon: low energy, low <LaTeX formula="p_{\rm T}" />

</div>
<div>
<CutflowBars :step="$clicks" />
<div class="take" v-click="1"><b>52,243 events, 96% <LaTeX formula="\tau" /> pairs.</b> Data / simulation = 1.00.</div>
</div>
</div>

<!--
The selection, in one slide. It follows the DELPHI tau analyses closely.

At object level: charged tracks must have hits in the vertex detector and stay away from the boundaries between the TPC sectors, where the momentum is poorly measured. Photons follow the DELPHI photon definition, and we keep those within 20 degrees of the leading track; they are the candidates for the neutral pions.

At event level: the event is split into two hemispheres. We ask for one charged particle in each, with opposite charge, in the barrel.

Then the backgrounds. A tau pair loses energy to neutrinos. Electron pairs and muon pairs do not: both particles carry the full beam momentum and are exactly back to back. So we cut on acollinearity, on the calorimeter energy against the momentum for the electrons, and on the total momentum for the muons. Two-photon events are removed by asking for some energy and transverse momentum.

The chart on the right shows the data events left after each group of cuts, and what the simulation says they are made of.

[click] At the end: 52,243 events, of which 96 percent are tau pairs in the simulation, and data and simulation agree in number to better than one percent. Which decay each tau took is not decided here. That is the job of the model.

Source: cutflow of the 8 December update. Tau share = Z->tautau / MC total at that step.
-->

<style>
.cols ul > li { font-size:18px; margin-bottom:10px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.2px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
.take { margin-top:10px; padding:10px 16px; font-size:17px; white-space:nowrap; color:var(--model-fg); background:var(--model-panel); border-left:3px solid var(--model-accent); }
.take b { color:var(--model-accent); }
</style>
