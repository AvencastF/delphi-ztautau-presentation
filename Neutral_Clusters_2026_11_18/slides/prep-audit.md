---
class: st pres dense
---

# Independent audit of the C code path: the rule is correct, but the outputs were not ready for ML and fit inputs

<div class="st-sub"><span class="tag open">open</span> read-only audit of tau_analysis 8eb8db5 (independent agent) · fixes committed in 6008f40 and run in full (slides 80, 92–106)</div>

<div class="co ok"><b>Verdict</b><span class="id">select_neutrals</span> matches the C specification: 0 mismatches on 21 archived rows and 3,902 random events. Cuts act on the intended lists; event sums, constituents and the neutrino solution agree with each other.</div>

<table class="sm">
<thead><tr><th>#</th><th>Finding (all listed as blocking ML and fit inputs)</th><th>Status</th></tr></thead>
<tbody>
<tr><td>1</td><td>Written <span class="id">particle_detector</span> holds every MAIN particle, without a kept or dropped flag; the ML converter reads it (now: objects only, owner)</td><td>single-list design; in 6008f40</td></tr>
<tr><td>2</td><td>The neutral setting is not in the Parquet metadata or the skim manifest</td><td>in 6008f40</td></tr>
<tr class="hl"><td>3</td><td>Events with photon codes 56/57/58 skip the rule: about 1 % of selected rows (data 61 of 6000, <LaTeX formula="Z\to\mu\mu" /> 2.4 %; old skim, no <LaTeX formula="Z\to\tau\tau" />)</td><td>decided by owner (failed candidates); in 6008f40</td></tr>
<tr><td>4</td><td>The C branch is barely tested</td><td>new tests in 6008f40 (unreachability, codes, constructed events)</td></tr>
<tr><td>5</td><td>C is not tied to the photon working point</td><td>in 6008f40</td></tr>
<tr><td>6</td><td>A neutral with only a PHOT_Pi0ID row has no record</td><td>decided by owner (photon candidate); in 6008f40</td></tr>
<tr><td>7, 8</td><td>Diagnostics mix the full and the reduced list</td><td>single-list design; in 6008f40</td></tr>
</tbody>
</table>

<div class="st-cap">The guide records no per-finding severity grade; the audit lists all eight under "not ready for ML and fit inputs". The rate in finding 3 is from a 14 November run and was not re-measured.</div>

<div class="st-source">Source: guide 2026-11-18 "independent audit of the C code path, and owner answers" (no separate audit report file found locally). Status column: coordinator's message of 2026-11-18.</div>
