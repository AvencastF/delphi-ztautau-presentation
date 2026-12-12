---
layout: model
---

# Data and simulation after the preselection

::stage::

<div class="pl">
<figure><img src="/figures/presel_leadtrack_hemi0_p_over_pbeam.png" alt="Leading track momentum over beam momentum"><figcaption>momentum of the leading track / beam momentum</figcaption></figure>
<figure><img src="/figures/presel_visible_tautau_mass.png" alt="Visible mass of the pair"><figcaption>visible mass of the <LaTeX formula="\tau" /> pair</figcaption></figure>
</div>

<div class="take"><b>Points: data. Histograms: simulation, split by true decay.</b> Calibrated, before any fit.</div>

<!--
Two distributions after this selection. Points are the data, the stacked histograms are the simulation, split by the true decays of the two taus; the lower panels show the ratio.

Left, the momentum of the leading track in one hemisphere, in units of the beam momentum. Right, the visible mass of the pair. The muon pairs and the Bhabha events that remain sit at the upper end, where both particles carry the full beam momentum.

These are after our calibration and before any fit: nothing has been adjusted to the data here. The agreement is at the few percent level over the whole range.

Source: artifacts/selection-r7-calib-20261201 (r7 selection, which is the selection of the final production; calibration constants of 1 December).
-->

<style>
.pl { display:grid; grid-template-columns:repeat(2, 424px); gap:24px; justify-content:center; }
.pl figure { margin:0; }
.pl img { width:100%; display:block; border-radius:6px; background:#fff; }
.pl figcaption { margin-top:3px; font-size:13.5px; text-align:center; color:var(--model-muted); white-space:nowrap; }
.take { margin-top:10px; padding:9px 18px; font-size:17.5px; white-space:nowrap; color:var(--model-fg); background:var(--model-panel); border-left:3px solid var(--model-accent); }
.take b { color:var(--model-accent); }
</style>
