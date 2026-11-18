---
class: st pres
---

# Decision: definition C, 20 degree cone

<div class="st-sub"><span class="tag decision">owner decision</span> 18 November, after the cost plots · supersedes the earlier B20 candidate · nominal since 15c42f0 (slide 105)</div>

<div class="st-cols st-cols-21">
<table class="sm">
<thead><tr><th>Object</th><th>Rule under C20</th></tr></thead>
<tbody>
<tr><td>Charged tracks</td><td>all kept (selection unchanged)</td></tr>
<tr><td>Neutral with a photon record (selected or failed)</td><td>kept</td></tr>
<tr class="hl"><td>Neutral without a photon record</td><td>kept only if its hemisphere has a lead track, has no selected photon, and the neutral lies within 20 deg of that lead track; dropped otherwise</td></tr>
<tr><td>Hemispheres and lead tracks</td><td>from charged tracks only (thrust axis of the tracks)</td></tr>
</tbody>
</table>
<div>
<div class="kv"><h3>Configuration</h3><dl>
<dt>Block</dt><dd><span class="id">objects.neutral_selection</span></dd>
<dt>mode</dt><dd><span class="id">photon_record_or_cone</span></dd>
<dt>cone_deg</dt><dd>20</dd>
<dt>cone_hemispheres</dt><dd><span class="id">without_selected_photon</span></dd>
<dt>Code</dt><dd><span class="id">analysis/physics.py</span>, <span class="id">select_neutrals</span>, commit 8eb8db5</dd>
</dl></div>
</div>
</div>

<div class="co decision" style="margin-top:12px"><b>Owner</b>"From here, I think it's super clear. Let's use C." The <LaTeX formula="K^0_L" /> energy loss is not counted as a signal cost (owner, earlier: "we don't care about Kaon").</div>

<div class="st-source">Source: owner decision 2026-11-18 relayed by the coordinator; tau_analysis 8eb8db5 analysis/physics.py select_neutrals and README "Neutral selection (2026-11-18)".</div>
