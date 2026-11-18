---
class: st pres
---

# Removing non-photon HCAL neutrals alone halves the mass <LaTeX formula="\chi^2" />; removing all of them gives 23.0 / 23

<div class="st-sub"><span class="tag data">data</span> origin job 61493908 · calibrated run, full statistics · visible mass rebuilt without one class of non-photon neutral at a time · 23 bins, 4–96 GeV</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:330px"><ZoomablePlot src="/figures/mass_without_origin.png" alt="visible-mass rate chi2 when each class of non-photon neutral is removed" /></div>
<table class="sm num first-nw">
<thead><tr><th>Mass built</th><th>75–96 GeV data / MC</th></tr></thead>
<tbody>
<tr><td>Nominal</td><td><LaTeX formula="1.145\pm0.026" /></td></tr>
<tr><td>Without non-photon HCAL</td><td><LaTeX formula="1.097\pm0.030" /></td></tr>
<tr><td>Without failed HPC candidates</td><td><LaTeX formula="1.130\pm0.027" /></td></tr>
<tr class="hl"><td>Without all non-photon</td><td><LaTeX formula="1.055\pm0.031" /></td></tr>
</tbody>
</table>
</div>

<div class="st-cap">Without the HPC selected and failed objects together (not only the failed ones) the <LaTeX formula="\chi^2" /> is 72.9 and 75–96 GeV goes to <LaTeX formula="1.31\pm0.08" />: the selected HPC photons are needed to describe the mass.</div>

<div class="st-source">Source: visible_mass_20261117/origin/out/T5_mass_variants.csv (chi2 and r/e 75-96 columns; figure redrawn).</div>
