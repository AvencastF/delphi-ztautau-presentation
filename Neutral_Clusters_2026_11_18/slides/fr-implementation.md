---
class: st pres
---

# Implementation: one setting, <span class="id">objects.neutral_selection</span>, with today's behaviour as the default

<div class="st-sub"><span class="tag sel">sel</span> tau_analysis 8eb8db5 (pushed; NERSC checkout fast-forwarded, file hashes identical) · B20 was the candidate configuration; the owner later chose C20 (same option, <span class="id">cone_hemispheres: without_selected_photon</span>)</div>

<table>
<thead><tr><th>Mode</th><th>Parameters</th><th>Neutrals kept</th></tr></thead>
<tbody>
<tr><td><span class="id">all</span> (default)</td><td>none</td><td>every neutral: every earlier run, unchanged</td></tr>
<tr class="hl"><td><span class="id">photon_record_or_cone</span></td><td><span class="id">cone_deg</span> in (0, 180]; <span class="id">cone_hemispheres: all</span></td><td>option B: any neutral with a photon record (selected or failed); a no-record neutral only within <span class="id">cone_deg</span> of its hemisphere's lead</td></tr>
<tr><td><span class="id">photon_record_or_cone</span></td><td><span class="id">cone_hemispheres: without_selected_photon</span></td><td>option C: the cone only in hemispheres without a selected photon</td></tr>
</tbody>
</table>

<div class="st-cols st-cols-2" style="margin-top:12px">
<div class="kv"><h3>Candidate configuration</h3><dl>
<dt>File</dt><dd><span class="id">configs/studies/analysis_nominal_neutral_b20.yaml</span></dd>
<dt>Content</dt><dd>the nominal plus <span class="id">mode: photon_record_or_cone, cone_deg: 20</span>; identical otherwise (resolved configs compared)</dd>
<dt>New variables</dt><dd><span class="id">neutral_constituent_dropped_count</span>, <span class="id">_dropped_energy</span> (0 under the default)</dd>
</dl></div>
<div class="kv"><h3>Local checks</h3><dl>
<dt>Default outputs</dt><dd>identical on the 21 archived pilot rows, apart from the two new columns</dd>
<dt>Tests</dt><dd>48 pass, 11 fail, the same set as before (5 pre-existing failures, 6 spin tests need scipy)</dd>
<dt>Review</dt><dd>diff audited by the coordinator; five affected tests rerun</dd>
</dl></div>
</div>

<div class="st-source">Source: tau_analysis commit 8eb8db5 (message, analysis/physics.py neutral_selection and select_neutrals, config file, README "Neutral selection (2026-11-18)"); guide 2026-11-18 implementation entry.</div>
