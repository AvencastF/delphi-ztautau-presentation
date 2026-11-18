---
class: st pres
---

# Shower sums under C20: who owns the electromagnetic shower energy, and what option S1 could remove

<div class="st-sub"><span class="tag data">data</span> <span class="tag sim">sim</span> job 61520834 (one CPU node, about 10 min) · calibrated run · C20 re-implemented in the study code · S0 = sums unchanged, S1 = sums follow the reduced list · owner chose S0</div>

<div class="st-cols st-cols-21">
<table class="sm num first-nw">
<thead><tr><th>HPC and FEMC shower energy per event [GeV]</th><th>Data</th><th><LaTeX formula="Z\to\tau\tau" /> MC</th></tr></thead>
<tbody>
<tr><td>Owned by a charged particle</td><td>8.33</td><td>7.92</td></tr>
<tr><td>Owned by a kept neutral</td><td>9.38</td><td>9.17</td></tr>
<tr class="hl"><td>Owned only by neutrals dropped by C20</td><td>0.097</td><td>0.055</td></tr>
<tr class="hl"><td>Owned by non-accepted MAIN particles</td><td>0.84</td><td>0.96</td></tr>
<tr><td>Dropped-neutral energy per event</td><td>1.35</td><td>1.02</td></tr>
<tr><td>Share of it reachable by S1</td><td>7.1 %</td><td>5.4 %</td></tr>
<tr><td>Dropped HPC showers (unweighted)</td><td>1</td><td>108 of 5.3 M rows</td></tr>
</tbody>
</table>
<div>
<div class="co ok"><b>S1 rule</b>Drop an HPC or FEMC shower from a sum only when every MAIN owner is a neutral dropped by C20. Shared showers: none.</div>
<div class="co warn"><b>Affected sums</b><LaTeX formula="E_{\rm rad}" />, the cone sums, the branching-paper <LaTeX formula="E_{\rm vis}" />. <LaTeX formula="E_{\rm ass}" /> and the PE veto are identical under S0 and S1 by construction.</div>
<div class="co open"><b>Separate fact</b>Showers of non-accepted MAIN particles (0.84 GeV per data event) enter these sums today, and still will under S0 (census: slides 88–90).</div>
</div>
</div>

<div class="st-source">Source: variants/out_showersums/H1_feasibility.csv (em_energy_* per event, dropped_energy_per_evt, frac_dropped_energy_reachable_by_S1, dropped_hpc_showers, em_energy_shared_per_evt); guide 2026-11-18 shower-sums entry.</div>
