---
class: st pres
---

# Who reads non-accepted particles today: two shower sums, the <LaTeX formula="\rho" /> <LaTeX formula="\pi^0" /> pass and both ML converters; the event variables do not

<div class="st-sub"><span class="tag open">open</span> code read 18 November · owner decision: remove them from the written particle collection in the same change as the single list</div>

<table>
<thead><tr><th>Reader</th><th>Use</th><th>After the change</th></tr></thead>
<tbody>
<tr><td><span class="id">paper_calorimetry</span>, <span class="id">evis_branch</span></td><td>shower-level sums</td><td>unchanged (detector-level layer may include their showers)</td></tr>
<tr class="hl"><td><span class="id">joint_fit/rho_pi0_pass.py</span></td><td>hemisphere visible sum and neutral classification, no acceptance filter</td><td>output will change; compare on the first run (owner <LaTeX formula="\rho" /> baseline)</td></tr>
<tr class="hl"><td>EveNet-Align converter on NERSC (<span class="id">convert.py:206-245</span>)</td><td>tokens; no SelectionFlag use, only the below-1-GeV-without-EMNC rule</td><td>inputs change; converter change and retraining needed</td></tr>
<tr><td><span class="id">ztautau_ml_pipeline/detector_inputs.py</span></td><td>reads <span class="id">particle_detector</span>; refuses gaps in <span class="id">main_index</span> (line 113)</td><td>needs a change before ML use</td></tr>
<tr><td>Event variables (<span class="id">physics.objects</span>)</td><td>accepted particles only</td><td>unchanged</td></tr>
</tbody>
</table>

<div class="co open" style="margin-top:12px"><b>Not shown</b>No link between these particles and the ML data/MC disagreement is demonstrated.</div>

<div class="st-source">Source: guide 2026-11-18 census entry (readers) and owner decision "written particle collection holds object-level objects only".</div>
