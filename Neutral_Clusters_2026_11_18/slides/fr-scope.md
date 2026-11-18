---
class: st pres
---

# What follows the new neutral list and what deliberately does not

<div class="st-sub"><span class="tag sel">sel</span> tau_analysis 8eb8db5 · thrust axis, hemispheres and leads are built from charged tracks only, so the list does not feed back into its own definition</div>

<div class="st-cols st-cols-2">
<table>
<thead><tr><th>Follows the list</th></tr></thead>
<tbody>
<tr><td><LaTeX formula="E_{\rm vis}" />, <LaTeX formula="p_T" /> and so the <span class="id">energy</span> and <span class="id">transverse</span> preselection cuts</td></tr>
<tr><td>Visible <LaTeX formula="\tau" /> and <LaTeX formula="\tau\tau" /> systems (visible mass)</td></tr>
<tr><td>Hemisphere neutral energies and counts, <span class="id">neutral_constituent_*</span>, <span class="id">neutral_combined_*</span></td></tr>
<tr><td>Neutral momentum sums and the analytic neutrino solution</td></tr>
</tbody>
</table>
<table>
<thead><tr><th>Keeps every accepted neutral</th></tr></thead>
<tbody>
<tr><td>Photon records and the 98-160 photon selection</td></tr>
<tr><td>Classic <LaTeX formula="e" />, <LaTeX formula="\mu" />, <LaTeX formula="\pi" />, <LaTeX formula="\rho" /> identification and the <LaTeX formula="\pi^0" /> builder</td></tr>
<tr><td><LaTeX formula="E_{\rm rad}" />, branching-paper visible energy, the PE veto</td></tr>
<tr><td>Paper NN diagnostics and <span class="id">particle_detector</span></td></tr>
</tbody>
</table>
</div>

<div class="co warn" style="margin-top:12px"><b>Edge cases</b>Without photon records every neutral is kept and the dropped values are invalid. A no-record neutral in a hemisphere without a lead track is dropped.</div>

<div class="st-source">Source: tau_analysis README "Neutral selection (2026-11-18)"; analysis/physics.py select_neutrals docstring (8eb8db5); commit message.</div>
