---
class: st pres
---

# C20 is the nominal: committed as 15c42f0 and deployed on NERSC; a one-command launcher exists, not yet run in an allocation

<div class="st-sub"><span class="tag decision">owner decision</span> 18 November: "I've already decided to use C as nominal." · tau_analysis 15c42f0 on main (parent 6008f40), pushed; NERSC fast-forwarded, revision and file hashes verified</div>

<div class="st-cols st-cols-2">
<table class="sm">
<thead><tr><th>Configuration</th><th>Content</th></tr></thead>
<tbody>
<tr class="hl"><td><span class="id">configs/analysis_nominal.yaml</span></td><td>carries C20; compiles to the plan of the full run (also the uncalibrated nominal)</td></tr>
<tr><td>Config without the key</td><td>keeps every neutral; old frozen plans unchanged</td></tr>
<tr><td><span class="id">studies/analysis_nominal_neutral_all.yaml</span></td><td>kept as the variation for systematics</td></tr>
<tr><td>Study configs b20, c20</td><td>removed</td></tr>
<tr><td>Validation record</td><td><span class="id">docs/validation/neutral_rule_c20_20261118</span>, 43 files, 784 kB</td></tr>
</tbody>
</table>
<div>
<div class="kv"><h3>How to run</h3><dl>
<dt>Launcher</dt><dd><span class="id">scripts/run_nominal.sh</span>; instructions in the README Quick start</dd>
<dt>Status</dt><dd>refusal checks done; not yet exercised inside an allocation</dd>
</dl></div>
<div class="kv" style="margin-top:8px"><h3>Tests</h3><dl>
<dt>Local</dt><dd>51 pass, 8 fail: two stale tests, six need scipy</dd>
<dt>Fresh clone</dt><dd>38 pass, 12 need test data not in git</dd>
</dl></div>
</div>
</div>

<div class="st-source">Source: guide 2026-11-18 "owner decision, C20 is the nominal neutral definition" and "nominal committed and deployed; ML pipeline pushed".</div>
