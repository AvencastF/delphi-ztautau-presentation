---
class: st pres
---

# Eight neutral selections were tested, removing from 2 % to 33 % of the neutrals

<div class="st-sub"><span class="tag sel">sel</span> calibrated run, full statistics · drop lists applied identically to data and MC · events not re-selected · neutrals with unknown photon status kept in every selection</div>

<table class="sm num first-nw">
<thead><tr><th>Selection</th><th>Neutrals dropped</th><th>Count, data</th><th>Count, MC</th><th>Energy, data</th><th>Energy, MC</th></tr></thead>
<tbody>
<tr><td>N0</td><td>none (today)</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>N1</td><td>HCAL-only, near angle <LaTeX formula=">10" /> deg</td><td>10.8 %</td><td>7.5 %</td><td>2.3 %</td><td>1.5 %</td></tr>
<tr><td>N2</td><td>HCAL-only, near angle <LaTeX formula=">20" /> deg</td><td>4.5 %</td><td>2.0 %</td><td>1.0 %</td><td>0.3 %</td></tr>
<tr><td>N3</td><td>N2 plus FEMC, STIC or no-shower no-record neutrals beyond 20 deg</td><td>8.0 %</td><td>4.7 %</td><td>2.5 %</td><td>1.2 %</td></tr>
<tr class="hl"><td>N4</td><td>every no-record neutral (failed candidates kept)</td><td>23.9 %</td><td>20.6 %</td><td>15.0 %</td><td>12.5 %</td></tr>
<tr class="hl"><td>N5</td><td>every non-photon neutral: tracks plus selected photons</td><td>33.3 %</td><td>28.3 %</td><td>17.7 %</td><td>14.5 %</td></tr>
<tr><td>N6</td><td>N3 plus non-photon neutrals below 1 GeV</td><td>17.9 %</td><td>14.9 %</td><td>3.5 %</td><td>2.1 %</td></tr>
<tr><td>N7</td><td>no-record neutrals without an HPC shower (<LaTeX formula="\rho" /> study only)</td><td colspan="4">not run on the event variables; in the <LaTeX formula="\rho" /> tables it differs from N4 by less than 1 in <LaTeX formula="\chi^2" /></td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:10px"><b>Note</b>"Near angle" is the smallest angle to any charged track. N7 differs from N4 only by no-record HPC objects, of which data have two.</div>

<div class="st-source">Source: visible_mass_20261117/variants/variants.py and rho_analyse.py headers; variants/out/V1_selection_fractions.csv; variants/out_rho/R2_response.csv, R3_hemi_mass_datamc.csv (N4 vs N7).</div>
