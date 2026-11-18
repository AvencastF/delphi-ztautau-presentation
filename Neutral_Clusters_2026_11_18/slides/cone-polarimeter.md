---
class: st pres
---

# <LaTeX formula="\rho" /> polarimeter proxy: B20 changes the energy-asymmetry bias by at most 0.005; A and C20 by 0.010 in part 1

<div class="st-sub"><span class="tag sim">sim</span> job 61500458 · true <LaTeX formula="\rho" /> hemispheres · bias = median of reconstructed minus generator · half-width as before</div>

<table class="sm num first-nw">
<thead><tr><th rowspan="2">Part</th><th colspan="4">Asymmetry bias</th><th colspan="4">Asymmetry half-width</th><th colspan="4"><LaTeX formula="x" /> bias</th></tr>
<tr><th>N0</th><th>A</th><th>B20</th><th>C20</th><th>N0</th><th>A</th><th>B20</th><th>C20</th><th>N0</th><th>A</th><th>B20</th><th>C20</th></tr></thead>
<tbody>
<tr><td>0</td><td>0.306</td><td>0.543</td><td>0.311</td><td>0.311</td><td>0.526</td><td>0.673</td><td>0.530</td><td>0.530</td><td><LaTeX formula="-0.102" /></td><td><LaTeX formula="-0.147" /></td><td><LaTeX formula="-0.103" /></td><td><LaTeX formula="-0.103" /></td></tr>
<tr class="hl"><td>1</td><td>0.026</td><td>0.036</td><td>0.028</td><td>0.036</td><td>0.090</td><td>0.092</td><td>0.090</td><td>0.092</td><td><LaTeX formula="-0.021" /></td><td><LaTeX formula="-0.027" /></td><td><LaTeX formula="-0.022" /></td><td><LaTeX formula="-0.027" /></td></tr>
<tr><td>2</td><td>0.000</td><td>0.009</td><td>0.001</td><td>0.009</td><td>0.107</td><td>0.086</td><td>0.104</td><td>0.086</td><td><LaTeX formula="-0.001" /></td><td><LaTeX formula="-0.006" /></td><td><LaTeX formula="-0.002" /></td><td><LaTeX formula="-0.006" /></td></tr>
<tr><td>3+</td><td><LaTeX formula="-0.105" /></td><td><LaTeX formula="-0.087" /></td><td><LaTeX formula="-0.102" /></td><td><LaTeX formula="-0.087" /></td><td>0.208</td><td>0.191</td><td>0.206</td><td>0.191</td><td>0.046</td><td>0.037</td><td>0.045</td><td>0.037</td></tr>
</tbody>
</table>

<div class="st-cols st-cols-2" style="margin-top:10px">
<div class="co ok"><b>What it tests</b>Asymmetry <LaTeX formula="(E_{\pi}-E_{\rm n})/(E_{\pi}+E_{\rm n})" />, with <LaTeX formula="E_{\rm n}" /> the energy of all kept neutrals in the hemisphere, and <LaTeX formula="x=E_{\rm hemi}/E_{\rm beam}" />, against the generator values.</div>
<div class="co warn"><b>What it does not test</b>The production's <LaTeX formula="\pi^0" /> builder and classic <LaTeX formula="\rho" /> ID use selected photons only and are untouched by every option. No polarisation fit, no angular polarimeter <LaTeX formula="\omega" />.</div>
</div>

<div class="st-source">Source: variants/out_cone/S2_rho_polarimeter_proxy.csv; definitions cone_scan.py lines 150-157; classic ID statement cone_scan.py step 3 (exclusive_id.py:170-176, id_diagnostics.py:20-58).</div>
