---
class: st pres dense
---

# Provenance: productions, revisions, jobs and subsets

<div class="st-sub">All work local or on NERSC under owner-approved interactive jobs · studies diagnostic only · tau_analysis changed once: 8eb8db5 adds the switch, default unchanged</div>

<div class="st-cols st-cols-2">
<div class="kv"><h3>Production and code</h3><dl>
<dt>Run</dt><dd><span class="id">all-years-calib-chenhua-20261116</span>, tau_analysis 805ddb5, job 61425229</dd>
<dt>Code</dt><dd>tau_analysis bd064ef (studies), 8eb8db5 (B20), 6008f40 (C20 run), 15c42f0 (C20 nominal); ML pipeline 82736a3</dd>
<dt>Data</dt><dd>1992–1995, 132.09 <LaTeX formula="\mathrm{pb}^{-1}" /> after the P1 run rule (sum of the eight energy points, 132.086658)</dd>
<dt>P1 rule</dt><dd>vertex detector and TPC flags <LaTeX formula="\ge4" />, HPC, HCAB, MUB <LaTeX formula="\ge3" /> (owner, 10 November)</dd>
<dt>V0 classes</dt><dd>predictions made on <span class="id">nocalib-default-20261114</span>, joined by event identity</dd>
<dt>Muon pairs</dt><dd>uncalibrated control skim <span class="id">nocalib-llctrl-20261115</span>, P1 by run table</dd>
<dt>Clean-up</dt><dd>B20 run deleted (records kept locally); previous nominal run kept; test folders removed</dd>
</dl></div>
<div>
<div class="kv"><h3>Jobs (interactive QOS; one CPU node unless stated)</h3><dl>
<dt>61493669 to 61495515</dt><dd>failed launch; detector origin; variants N0–N6</dd>
<dt>61497226 to 61500458</dt><dd>noise; <LaTeX formula="\rho" /> by photon count; cone scan (31 selections)</dd>
<dt>61502662, 61502814</dt><dd>B20 closure; B20 full run (4 nodes, 37:47)</dd>
<dt>61520034, 61520834</dt><dd>cost plots; shower sums and purity (census: no job)</dd>
<dt>61522592 to 61523507</dt><dd>C20 full run (4 nodes, 40 min); <LaTeX formula="\rho" /> <LaTeX formula="\pi^0" /> pass; checks</dd>
</dl></div>
<div class="kv sim" style="margin-top:8px"><h3>Subsets</h3><dl>
<dt>First study</dt><dd>13 % of <LaTeX formula="Z\to\tau\tau" /> MC, rescaled</dd>
<dt>Event response</dt><dd>40,000 generated, 5,000 per point</dd>
<dt><LaTeX formula="\rho" /> response</dt><dd>80,000 generated, 10,000 per point</dd>
<dt>Cone scan</dt><dd>906,133 generated (first row group of every file)</dd>
</dl></div>
</div>
</div>



<div class="st-source">Source: guide entries of 16–18 November (incl. "clean-up, first part"); study logs (origin, variants incl. cone-job-61500458, noise); run_rho_job.sh; step_d.py, step_h.py headers.</div>
