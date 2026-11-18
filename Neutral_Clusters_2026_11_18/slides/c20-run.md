---
class: st pres
---

# C20 full run: the object-level change was committed and deployed, then run on all years with only the neutral rule changed

<div class="st-sub"><span class="tag data">data</span> <span class="tag sim">sim</span> 18 November · owner approved commit, deployment, full run and comparison jobs · closure against the scan skipped at the owner's instruction</div>

<div class="st-cols st-cols-2">
<div class="kv"><h3>Code</h3><dl>
<dt>Commit</dt><dd>tau_analysis 6008f40 on main (parent 8eb8db5), pushed; NERSC fast-forwarded</dd>
<dt>Verified</dt><dd>same HEAD both sides; sha256 identical for seven analysis files and the C20 config</dd>
<dt>Tests</dt><dd>48 pass, the same 11 known failures</dd>
<dt>Config</dt><dd><span class="id">configs/studies/analysis_nominal_neutral_c20.yaml</span></dd>
<dt>Default</dt><dd>at the time of the run unchanged; C20 became the nominal in 15c42f0 (slide 105)</dd>
</dl></div>
<div class="kv"><h3>Run and jobs</h3><dl>
<dt>Run</dt><dd><span class="id">all-years-calib-chenhua-neutral-c20-20261118</span></dd>
<dt>61522592</dt><dd>full run, 4 CPU nodes, 40 min, exit 0; script refuses any revision but 6008f40</dd>
<dt>61523507</dt><dd>full-statistics checks, 1 node, 2 min 37 s</dd>
<dt>61523238</dt><dd><LaTeX formula="\rho" /> <LaTeX formula="\pi^0" /> pass, old against new, 1 node, about 25 min</dd>
<dt>Reference</dt><dd>N0 = <span class="id">all-years-calib-chenhua-20261116</span>; B20 run of slides 57–69</dd>
</dl></div>
</div>

<div class="co ok" style="margin-top:10px"><b>Same</b>Inputs, Chen-Hua calibration, P1 run tables, MC normalisation and plot binning as the N0 and B20 runs. No warning or error in run and plot logs (subagent reading).</div>

<div class="st-source">Source: guide 2026-11-18 "object-level change committed and deployed", "full run of C20 on all years", "full-statistics checks", "rho pi0 pass"; fullrun/launch_c20.sh (revision check).</div>
