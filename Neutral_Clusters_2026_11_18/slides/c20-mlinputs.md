---
class: st pres
---

# ML inputs on the new files: both converters read v2; tokens per event drop from about 5 to 3.8; nothing retrained

<div class="st-sub"><span class="tag ml">ml</span> <span class="tag data">data</span> ztautau_ml_pipeline 82736a3 pushed; EveNet-Align branch Ztautau-dev changed locally, not committed · v1 output bit-identical · 7-slot token layout unchanged · sample: all-years data, one 1994 <LaTeX formula="Z\to\tau\tau" /> shard</div>

<table class="num first-nw">
<thead><tr><th>Per event</th><th><LaTeX formula="Z\to\tau\tau" /> v1</th><th><LaTeX formula="Z\to\tau\tau" /> v2</th><th>Data v1</th><th>Data v2</th></tr></thead>
<tbody>
<tr><td>Written particles</td><td>5.35</td><td>3.85</td><td>6.02</td><td>3.92</td></tr>
<tr><td>Removed by the converter's sub-GeV neutral rule</td><td>0.306</td><td>0.093</td><td>0.774</td><td>0.088</td></tr>
<tr><td>Dropped for capacity</td><td>0.044</td><td>0</td><td>0.089</td><td>0.0001</td></tr>
<tr class="hl"><td>Tokens</td><td>5.00</td><td>3.75</td><td>5.16</td><td>3.83</td></tr>
</tbody>
</table>

<div class="st-cap">Particles removed by tau_analysis that were tokens in v1, per event (<LaTeX formula="Z\to\tau\tau" /> | data): charged or other 0.60 | 0.62; neutral 0.64 | 0.70.</div>

<div class="st-cols st-cols-2" style="margin-top:8px">
<div class="co open"><b>Open</b>The converter's own sub-GeV neutral rule on v2 files: keep, switch off, or recheck (owner).</div>
<div class="co open"><b>Not done</b>Reconversion, prediction, retraining.</div>
</div>

<div class="st-source">Source: guide 2026-11-18 "ML converters read the object-level v2 skims" and "nominal committed"; tmp/ml_v2_inputs_20261118/evidence/stages-ztautau.json, stages-data.json (per_event_mean; matched.removed_by_tau_analysis_per_event_by_v1_converter_fate).</div>
