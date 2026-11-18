---
class: st pres dense
---

# Implementation: reviewed locally, then committed as 6008f40 and deployed; run in full (slides 92–106)

<div class="st-sub"><span class="tag open">open</span> on top of tau_analysis 8eb8db5 · committed and deployed as 6008f40 later on 18 November</div>

<div class="st-cols st-cols-2">
<table class="sm">
<thead><tr><th>Implemented (6008f40)</th></tr></thead>
<tbody>
<tr><td><span class="id">events.object_level</span>: objects, hemispheres from tracks, photon quality, record indices including PHOT_Pi0ID, <span class="id">physics.reduce_objects</span></td></tr>
<tr><td>Single <span class="id">variables</span> pass on the reduced list</td></tr>
<tr><td>Codes 56/57/58 in <span class="id">CONVERSION_CODES</span> (failed candidates)</td></tr>
<tr><td>Shower sums read only the <span class="id">shower_owners</span> masks (unchanged layer)</td></tr>
<tr><td>Per-hemisphere <span class="id">neutral_dropped_{count,energy}_hemi{0,1}</span></td></tr>
<tr><td><span class="id">objects</span> provenance in Parquet metadata and manifest</td></tr>
<tr><td>Cone rule refused unless working point <span class="id">delphi_98160</span></td></tr>
<tr><td>Config <span class="id">configs/studies/analysis_nominal_neutral_c20.yaml</span></td></tr>
<tr><td>Object-only <span class="id">particle_detector</span></td></tr>
</tbody>
</table>
<table class="sm">
<thead><tr><th>Evidence and limits</th><th></th></tr></thead>
<tbody>
<tr><td>21 archived rows, <span class="id">mode: all</span></td><td>differs from 8eb8db5 only by 34 removed non-objects in 12 rows and renamed counters (coordinator)</td></tr>
<tr><td>Tests</td><td>unreachability of non-objects and dropped neutrals; suite 48 pass, same 11 known failures</td></tr>
<tr class="hl"><td>Since then</td><td>commit 6008f40, deployed; full run 61522592; closure against the scan skipped (owner)</td></tr>
<tr><td>ML converters</td><td>refuse the new files (gaps in <span class="id">main_index</span>) until changed</td></tr>
<tr><td><LaTeX formula="\rho" /> <LaTeX formula="\pi^0" /> pass</td><td>compared (job 61523238): only the hemisphere visible mass changes</td></tr>
<tr><td>Behaviour change</td><td>a malformed neutral dropped by the rule no longer invalidates its event; rate not counted</td></tr>
</tbody>
</table>
</div>

<div class="st-source">Source: guide 2026-11-18 "single-list implementation reviewed ..."; tau_analysis working tree (git status, README, docs/agent/DEVELOPMENT.md); the "34 non-objects in 12 rows" figure is from the coordinator's message, no local file records it.</div>
