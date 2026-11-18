---
class: st pres
---

# Status of C20: the nominal since 15c42f0, run on all years; ML retraining and the spin check are not done

<div class="st-sub"><span class="tag open">open</span> as of 18 November · B20 results: slides 57–69; C20 full run and nominal: slides 92–106</div>

<table class="sm">
<thead><tr><th>Step</th><th>B20 (earlier candidate)</th><th>C20 (owner's choice)</th></tr></thead>
<tbody>
<tr><td>Cone scan (signal response, data/MC)</td><td>done (job 61500458)</td><td>done (job 61500458)</td></tr>
<tr><td>Code</td><td>8eb8db5</td><td>6008f40 (single object list; committed, deployed)</td></tr>
<tr><td>Closure of the code against the scan</td><td>done (job 61502662)</td><td><b>skipped</b> (owner); indirect: equal to B20 without a selected photon, <LaTeX formula="\rho" /> pass emulation agrees (slides 102, 103)</td></tr>
<tr><td>Full run</td><td>done (job 61502814)</td><td>done (job 61522592); checks job 61523507</td></tr>
<tr><td>Nominal configuration</td><td>not applicable</td><td>done: 15c42f0, deployed; launcher not yet run in an allocation</td></tr>
<tr><td>Classic <LaTeX formula="\pi" /> and <LaTeX formula="\rho" /> purity</td><td>measured, unchanged (job 61520834)</td><td>measured, unchanged (job 61520834); ML classes <b>not measured</b></td></tr>
<tr><td>Photon codes 56–58</td><td colspan="2">decided by the owner: failed candidates, kept</td></tr>
<tr><td>Shower sums</td><td colspan="2">decided by the owner: S0, unchanged detector-level layer</td></tr>
<tr><td>Non-accepted particles in the written file</td><td colspan="2">decided by the owner: removed</td></tr>
<tr><td><LaTeX formula="\rho" /> <LaTeX formula="\pi^0" /> pass, old against new</td><td>not run</td><td>done (job 61523238): unchanged except hemisphere visible mass</td></tr>
<tr><td>ML converters for v2 files</td><td>not applicable</td><td>pipeline 82736a3 pushed; EveNet-Align local, uncommitted</td></tr>
<tr><td>ML reconversion and retraining; spin check</td><td>not done</td><td><b>not done</b></td></tr>
</tbody>
</table>

<div class="st-source">Source: coordinator's status of 2026-11-18; guide 2026-11-18 entries on the single list, the audit, photon codes and shower sums (slides 79–91) and the C20 full run (slides 92–106); tau_analysis 15c42f0 (nominal C20).</div>
