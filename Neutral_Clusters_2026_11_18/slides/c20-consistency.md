---
class: st pres
---

# Consistency of the C20 run: equal to B20 where it should be, no invalid counters, object-only v2 files

<div class="st-sub"><span class="tag data">data</span> <span class="tag sim">sim</span> job 61523507 (all processes, full statistics) unless stated</div>

<table class="sm num first-nw">
<thead><tr><th>Check</th><th>Result</th></tr></thead>
<tbody>
<tr class="hl"><td>C20 vs B20, events without a selected photon in both runs</td><td>visible mass, <LaTeX formula="E_{\rm vis}" />, <LaTeX formula="p_T" /> identical in 1,499,574 events</td></tr>
<tr><td>No photon in C20, valid non-zero photon count in B20</td><td>0 events</td></tr>
<tr><td>No photon in C20, invalid count in B20 (codes 56/57/58 before the fix)</td><td>10,532 events</td></tr>
<tr><td>No-photon events selected in C20 only / B20 only</td><td>2 / 0</td></tr>
<tr><td>Selected data events with a code 56/57/58 record</td><td>709 (8 with a passing record); photon counts invalid in N0</td></tr>
<tr><td>Dropped-neutral counters invalid</td><td>0 in every process</td></tr>
<tr><td>File format and metadata</td><td><span class="id">tau-analysis-selected-v2</span>, <span class="id">objects</span> with the C20 rule and <span class="id">particle_collection: object_level</span></td></tr>
<tr><td>Written particles per event, N0 to C20 (small matched samples)</td><td>data 6.12 to 3.93 (1,985 events); <LaTeX formula="Z\to\tau\tau" /> 5.10 to 3.75 (732 events)</td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:10px"><b>Not counted</b>The rate of malformed neutrals dropped by the rule, which no longer invalidate their event.</div>

<div class="st-source">Source: fullrun/report_c20/out/B_c20_vs_b20_no_photon.csv, C_codes_565758_events.csv (data rows; n_pass), D_dropped_counters_invalid.csv, E_collection_and_metadata.csv.</div>
