---
class: st pres
---

# The visible <LaTeX formula="\tau\tau" /> mass has <LaTeX formula="\chi^2 = 70.7/23" />, with a data excess above 60 GeV

<div class="st-sub"><span class="tag data">data</span> calibrated run (Chen-Hua constants), 1992–1995, 132.09 <LaTeX formula="\mathrm{pb}^{-1}" />, P1 run rule · inclusive 1-prong/1-prong, <LaTeX formula="Z\to ee" /> not stacked · statistical errors</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:372px"><ZoomablePlot src="/figures/mvis_nominal.png" alt="visible tau-pair mass, data and stacked MC, with data/MC ratio" /></div>
<div>
<table class="sm num first-nw">
<thead><tr><th>Range [GeV]</th><th>Data</th><th>MC</th><th>Data / MC</th></tr></thead>
<tbody>
<tr><td>0–4</td><td>37</td><td>52.6</td><td><LaTeX formula="0.70\pm0.12" /></td></tr>
<tr><td>4–20</td><td>10,809</td><td>10,936.7</td><td><LaTeX formula="0.988\pm0.010" /></td></tr>
<tr><td>20–40</td><td>23,647</td><td>23,645.8</td><td><LaTeX formula="1.000\pm0.007" /></td></tr>
<tr><td>40–60</td><td>19,070</td><td>19,083.1</td><td><LaTeX formula="0.999\pm0.007" /></td></tr>
<tr class="hl"><td>60–75</td><td>6,331</td><td>5,962.6</td><td><LaTeX formula="1.062\pm0.013" /></td></tr>
<tr class="hl"><td>75–96</td><td>2,015</td><td>1,759.1</td><td><LaTeX formula="1.145\pm0.026" /></td></tr>
<tr><td><LaTeX formula="\ge 96" /></td><td>159</td><td>109.1</td><td><LaTeX formula="1.46\pm0.12" /></td></tr>
</tbody>
</table>
<div class="co warn"><b>Why it matters</b>The same neutrals enter the hemisphere masses and three EveNet event inputs (slide 110).</div>
<div class="st-cap">Uncalibrated run: <LaTeX formula="\chi^2" /> 87.8 / 23. Shape-only, calibrated: 68.0 / 22.</div>
</div>
</div>

<div class="st-source">Source: visible_mass_20261117/out/A_bins_calib.csv (figure, redrawn), A_ranges_calib.csv, A_summary.json.</div>

<!--
A_ranges_calib.csv ratios: 0.7035 +- 0.1188, 0.9883 +- 0.0096, 1.0001 +- 0.0065, 0.9993 +- 0.0073, 1.0618 +- 0.0135, 1.1455 +- 0.0260, 1.4580 +- 0.1191. Excess 368.4 (4.6 sigma) at 60-75, 255.9 (5.6 sigma) at 75-96. A_summary.json calib chi2 70.711/23, shape 68.026/22; nocalib 87.832/23.
Low-mass corner (guide): p_rad/p_beam < 0.025 has data 20 vs MC 90.6 (yy_qq 75.8); removing it moves 4-8 GeV from 0.93 to 0.97, chi2 only 70.7 -> 66.5. Separate effect.
-->
