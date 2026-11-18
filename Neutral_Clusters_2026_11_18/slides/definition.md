---
class: st pres
---

# Today every selected neutral enters the event variables, with no quality cut

<div class="st-sub"><span class="tag sel">sel</span> code as of tau_analysis bd064ef · neutral = accepted MAIN particle, no track, charge 0 (<span class="id">physics.py:296</span>)</div>

<table class="sm">
<thead><tr><th>Quantity</th><th>Code</th><th>Neutrals used</th></tr></thead>
<tbody>
<tr class="hl"><td>Visible energy <LaTeX formula="E_{\rm vis}" />, visible <LaTeX formula="p_T" /></td><td><span class="id">physics.py:308-311</span></td><td>all neutrals</td></tr>
<tr class="hl"><td>Visible <LaTeX formula="\tau" /> and <LaTeX formula="\tau\tau" /> systems (visible mass)</td><td><span class="id">physics.py:208-224, 383-389</span></td><td>all neutrals</td></tr>
<tr><td>Hemisphere neutral energies and counts</td><td><span class="id">physics.py:312-333</span></td><td>all neutrals</td></tr>
<tr><td>Hemisphere constituents and hemisphere masses</td><td><span class="id">physics.py:390-411</span></td><td>all neutrals</td></tr>
<tr><td>Combined neutral counts</td><td><span class="id">neutral_counts.py:20-54</span></td><td>all; split into selected and failed</td></tr>
<tr><td>Preselection: <LaTeX formula="E_{\rm vis}\ge 8" /> GeV, <LaTeX formula="p_T\ge0.4" /> GeV</td><td><span class="id">analysis_base.yaml:46-51</span></td><td>all neutrals</td></tr>
<tr><td><LaTeX formula="E_{\rm rad}" /></td><td><span class="id">physics.py:540-574</span></td><td>raw EM showers within 30 deg of each lead</td></tr>
<tr><td>Branching-paper visible energy</td><td><span class="id">physics.py:620-648</span></td><td>charged plus unlinked HPC and FEMC showers, no HCAL</td></tr>
<tr><td>Classic <LaTeX formula="\rho" /> and <LaTeX formula="\pi" /> identification</td><td><span class="id">id_diagnostics.py:20-58</span></td><td>selected photons with <LaTeX formula="\Delta R<0.3" />; <LaTeX formula="\rho" />: 1 or 2 of them, <LaTeX formula="0.5<m<1.04" /> GeV</td></tr>
</tbody>
</table>

<div class="co warn"><b>Inconsistent</b>Event variables sum all neutrals, the classic identification uses selected photons only, and <LaTeX formula="E_{\rm rad}" /> uses raw showers.</div>

<div class="st-source">Source: OBJECT_DEFINITION_PROPOSAL.md Section 2; tau_analysis/analysis/physics.py and configs/analysis_base.yaml read at bd064ef. ML inputs: slide 110.</div>
