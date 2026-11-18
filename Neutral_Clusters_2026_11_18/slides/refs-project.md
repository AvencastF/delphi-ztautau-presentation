---
class: st pres
---

# Our visible energy differs from DELPHI's; a converter README row on the HCAL collection is wrong

<div class="st-sub">Reference survey, 17 November · project code checked by the coordinator</div>

<table class="sm">
<thead><tr><th>Item</th><th>This project</th><th>DELPHI papers</th></tr></thead>
<tbody>
<tr class="hl"><td>Visible energy, mass, <LaTeX formula="p_T" /></td><td>charged plus all neutrals (<span class="id">physics.py:208-225, 308-331, 383-389</span>)</td><td>charged plus neutral EM [I: differs]</td></tr>
<tr><td>Branching-paper visible energy</td><td>charged plus unassigned EMNC (<span class="id">physics.py:648</span>)</td><td>same idea</td></tr>
<tr><td><LaTeX formula="E_{\rm rad}" /></td><td>EMNC in 30 deg cones (<span class="id">physics.py:531-541, 650-667</span>)</td><td>same idea</td></tr>
<tr><td>Legacy lep_tree_ana</td><td>visible four-vector = lead plus photon-coded neutrals only (<span class="id">DefineVariables.py:305-306</span>)</td><td></td></tr>
<tr><td>delphi-nanoaod</td><td>photons need HPC, STIC or FEMC energy; HCAL-only neutrals are not photons</td><td></td></tr>
<tr><td>ML pipeline (older)</td><td><span class="id">remove_neutral_non_photon: false</span></td><td></td></tr>
</tbody>
</table>

<div class="co open" style="margin-top:10px"><b>README error</b>The converter README says <span class="id">xsDST_HCAL_Showers</span> is empty for 92E2 (and 94C2). For longDST input this is wrong: <span class="id">Calorimeter.cpp:140-244</span> has no year condition, and pilot files show it filled. Likely a shortDST measurement [I]. Not fixed.</div>

<div class="st-source">Source: NEUTRAL_CLUSTER_REFERENCES.md Sections 5 and 6; guide entry of 17 November (reference survey).</div>
