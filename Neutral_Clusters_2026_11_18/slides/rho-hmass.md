---
class: st pres
---

# Hemisphere-mass data/MC improves in parts 0–2 when non-photon neutrals are dropped, gets worse in part 3+, and stays poor

<div class="st-sub"><span class="tag data">data</span> job 61498395 · calibrated run, full statistics · hemisphere visible mass 0.3–1.6 GeV, rate <LaTeX formula="\chi^2" /> · data and MC in the same part (not truth-split)</div>

<div class="st-cols st-cols-2">
<div class="st-fig" style="height:310px"><ZoomablePlot src="/figures/rho_hmass_chi2.png" alt="hemisphere mass rate chi2 by part for selections N0, N1, N4, N5" /></div>
<table class="sm num first-nw">
<thead><tr><th>Sample</th><th>ndf</th><th>N0</th><th>N1</th><th>N4</th><th>N5</th></tr></thead>
<tbody>
<tr><td>Part 0</td><td>26</td><td>219.4</td><td>82.6</td><td>59.6</td><td>77.1</td></tr>
<tr class="hl"><td>Part 1</td><td>26</td><td>288.6</td><td>121.6</td><td>109.1</td><td>56.1</td></tr>
<tr class="hl"><td>Part 2</td><td>26</td><td>233.1</td><td>122.7</td><td>88.7</td><td>58.8</td></tr>
<tr><td>Part 3+</td><td>26</td><td>43.6</td><td>56.1</td><td>75.0</td><td>85.3</td></tr>
<tr><td>V0 <LaTeX formula="\rho\rho" />, both hemispheres</td><td>26</td><td>218.0</td><td>114.9</td><td>85.5</td><td>46.2</td></tr>
<tr><td>Classic <LaTeX formula="\pi" /> leg</td><td>26</td><td>111.1</td><td>39.9</td><td>35.9</td><td>53.8</td></tr>
<tr style="opacity:.75"><td>Classic <LaTeX formula="\rho" /> leg (unreliable)</td><td>25</td><td>320.5</td><td>194.9</td><td>199.3</td><td>167.9</td></tr>
</tbody>
</table>
</div>

<div class="co open" style="margin-top:8px"><b>Unreliable row</b>The classic <LaTeX formula="\rho" /> leg requires <LaTeX formula="0.5<m<1.04" /> GeV for the track plus cone photons, so MC has bins with zero entries below 0.5 GeV (minimum MC bin 0). Its <LaTeX formula="\chi^2" /> is not a valid comparison. Superseded by the 0.5–1.04 GeV comparison of the cone scan (slide 50).</div>

<div class="st-source">Source: visible_mass_20261117/variants/out_rho/R3_hemi_mass_datamc.csv (chi2, ndf, min_mc_bin); figure redrawn from the same table.</div>
