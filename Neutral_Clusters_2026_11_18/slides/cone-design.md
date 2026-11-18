---
class: st pres
---

# Cone scan: 31 neutral selections tested with the preselection re-applied

<div class="st-sub"><span class="tag sel">sel</span> <span class="tag sim">sim</span> job 61500458 (one CPU node, about 9 min) · calibrated run, full statistics · tau_analysis bd064ef · diagnostic only, nothing adopted</div>

<div class="st-cols st-cols-2">
<table class="sm">
<thead><tr><th>Selection</th><th>No-record neutrals kept</th></tr></thead>
<tbody>
<tr><td>N0</td><td>all (today)</td></tr>
<tr><td>A</td><td>none (= N4)</td></tr>
<tr class="hl"><td>B<LaTeX formula="\theta" /></td><td>only within <LaTeX formula="\theta" /> of the hemisphere's lead track</td></tr>
<tr class="hl"><td>C<LaTeX formula="\theta" /></td><td>B<LaTeX formula="\theta" /> in part 0 hemispheres; none where the hemisphere has a selected photon</td></tr>
<tr><td><LaTeX formula="\theta" /></td><td>5, 10, 15, 20, 30, 45 deg</td></tr>
<tr><td>_F versions</td><td>same, with failed HPC candidates also dropped</td></tr>
<tr><td>Bax, Cax (10, 20 deg)</td><td>cone around the charged plus selected-photon axis instead of the lead</td></tr>
</tbody>
</table>
<div>
<div class="kv sim"><h3>Generator subset</h3><dl>
<dt>Events</dt><dd>906,133 <LaTeX formula="Z\to\tau\tau" /> (first row group of every file)</dd>
<dt>True <LaTeX formula="\rho" /></dt><dd>542,804 hemispheres</dd>
<dt><LaTeX formula="K^0_L" /></dt><dd>20,103 hemispheres</dd>
<dt>True <LaTeX formula="\pi" />, <LaTeX formula="a_1" /></dt><dd>221,669 and 191,069 hemispheres</dd>
</dl></div>
<div class="co ok"><b>New</b><LaTeX formula="E_{\rm vis}>8" /> GeV and <LaTeX formula="p_T>0.4" /> GeV are re-applied on the rebuilt variables. Closure: N0 passes both for every stored event.</div>
<div class="co warn"><b>Limit</b>Events can only be seen leaving; events entering through <LaTeX formula="p_T" /> are estimated, not counted.</div>
</div>
</div>

<div class="st-source">Source: variants/cone_scan.py header; logs/cone_step2_scan.log (31 selections, 906,133 events, hemisphere counts, closure); cone-job-61500458 log (bd064ef, 8:15 wall time of step 2); guide 2026-11-18 cone-scan entry.</div>
