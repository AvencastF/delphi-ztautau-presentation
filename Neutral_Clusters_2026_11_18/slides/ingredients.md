---
class: st pres
---

# Variables built from tracks and selected photons agree far better than those built from other neutrals

<div class="st-sub"><span class="tag data">data</span> calibrated run · <LaTeX formula="Z\to\tau\tau" /> MC: 13 % subset rescaled per energy point; other samples full · rate <LaTeX formula="\chi^2" /> per variable</div>

<div class="st-cols st-cols-2">
<table class="sm num first-nw">
<thead><tr><th>Built from tracks and selected photons</th><th><LaTeX formula="\chi^2" /> / ndf</th></tr></thead>
<tbody>
<tr><td>Mass of charged plus selected photons</td><td>24.0 / 23</td></tr>
<tr><td>Acollinearity</td><td>42.5 / 20</td></tr>
<tr><td>Selected-photon energy</td><td>57.4 / 30</td></tr>
<tr><td>Selected-photon count</td><td>54.4 / 7</td></tr>
<tr><td>Charged-pair mass</td><td>111.1 / 32</td></tr>
</tbody>
</table>
<table class="sm num first-nw">
<thead><tr><th>Built from non-photon neutrals</th><th><LaTeX formula="\chi^2" /> / ndf</th></tr></thead>
<tbody>
<tr><td>Mass of charged plus non-photon neutrals</td><td>105.2 / 23</td></tr>
<tr class="hl"><td>Non-photon neutral energy</td><td>1572.5 / 30</td></tr>
<tr class="hl"><td>Non-photon neutral count</td><td>1972.1 / 7</td></tr>
<tr><td>No-record neutral count</td><td>1371.4 / 7</td></tr>
<tr><td>Failed candidate count</td><td>789.0 / 6</td></tr>
</tbody>
</table>
</div>

<div class="co ok" style="margin-top:12px"><b>Reading</b>The mass of tracks plus selected photons is consistent with simulation. The disagreement sits in the other neutrals.</div>
<div class="co open"><b>Not clean</b>The charged-pair mass (111 / 32) and the selected-photon count are not good either; they are not followed up here.</div>

<div class="st-source">Source: visible_mass_20261117/out/D_ingredient_chi2_calib.csv (columns chi2, ndf); subset from step_d.py header.</div>
