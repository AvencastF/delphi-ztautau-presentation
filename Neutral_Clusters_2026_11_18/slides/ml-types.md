---
class: st pres
---

# By removed-particle type: the factor-7.6 data excess was never a token; HPC code-69 clusters, at data/MC 0.91, carry the largest loss

<div class="st-sub"><span class="tag ml">ml</span> <span class="tag data">data</span> job 61540848 · removed particles per event, <LaTeX formula="Z\to\tau\tau" /> MC against 61,399 data events · accuracy change from events that lost only one type</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:320px"><ZoomablePlot src="/figures/ml_types.png" alt="accuracy change against data/MC ratio of removed particles by type" /></div>
<table class="sm num first-nw">
<thead><tr><th>Type</th><th>MC</th><th>Data</th><th>Ratio</th></tr></thead>
<tbody>
<tr class="hl"><td>Rejected HCAL-only</td><td>0.064</td><td>0.492</td><td>7.64</td></tr>
<tr><td>C20-dropped HCAL-only</td><td>0.253</td><td>0.334</td><td>1.32</td></tr>
<tr><td>C20-dropped HPC</td><td>0.024</td><td>0.045</td><td>1.83</td></tr>
<tr class="hl"><td>Rejected HPC, code 69</td><td>0.219</td><td>0.198</td><td>0.91</td></tr>
<tr><td>Rejected HPC, code 59</td><td>0.097</td><td>0.070</td><td>0.72</td></tr>
<tr><td>Conversion-tagged tracks</td><td>0.291</td><td>0.334</td><td>1.15</td></tr>
</tbody>
</table>
</div>

<div class="st-cap">Code 69: 99 % within 20 deg of the lead, median 1.5 GeV, 34 % in true <LaTeX formula="\pi\,2\pi^0" /> legs (baseline 10.5 %); events losing only code 69: accuracy 0.765 to 0.706.</div>

<div class="st-source">Source: rho_study/neutral_types/out/tables/rates_data_mc.csv (scope removed, year all), loss_attribution.csv, neutral_types.csv (frac_V0_token 0 for rejected HCAL-only); guide 2026-11-18 entry.</div>
