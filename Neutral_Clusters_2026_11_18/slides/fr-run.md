---
class: st pres
---

# Full run with B20: same inputs, calibration and binning as the reference run; event counts identical up to the energy cut

<div class="st-sub"><span class="tag data">data</span> job 61502814 · B20, the earlier candidate; run beside the nominal one · default definition unchanged · nothing adopted</div>

<div class="st-cols st-cols-2">
<div class="kv"><h3>New run</h3><dl>
<dt>Name</dt><dd><span class="id">all-years-calib-chenhua-neutral-b20-20261118</span></dd>
<dt>Job</dt><dd>61502814, 4 CPU nodes, interactive QOS, 37:47</dd>
<dt>Code</dt><dd>tau_analysis 8eb8db5</dd>
<dt>Config</dt><dd><span class="id">configs/studies/analysis_nominal_neutral_b20.yaml</span></dd>
<dt>Status</dt><dd>run exit 0, both plot recipes done, comparison done</dd>
</dl></div>
<div class="kv"><h3>Reference run</h3><dl>
<dt>Name</dt><dd><span class="id">all-years-calib-chenhua-20261116</span></dd>
<dt>Job</dt><dd>61425229, same recipe and prepared inputs</dd>
<dt>Code</dt><dd>tau_analysis 805ddb5 (two commits before 8eb8db5 changed configs and plot binning)</dd>
<dt>Same</dt><dd>prepared inputs, Chen-Hua calibration, plot binning (guide)</dd>
<dt>Plots</dt><dd>the 17 November replot with the same binning</dd>
</dl></div>
</div>

<div class="co ok" style="margin-top:12px"><b>Cutflow</b>Data and MC counts are identical through every cut before <LaTeX formula="E_{\rm vis}" /> (440,247 events after <span class="id">relative_z</span>); differences start at the <span class="id">energy</span> cut (434,509 vs 434,098).</div>

<div class="st-source">Source: guide 2026-11-18 "Full run with the candidate neutral definition B20"; fullrun/launch_b20.sh; fullrun/compare/cutflow_by_year_process.csv (data, summed over years).</div>
