---
class: st pres
---

<script setup>
import ZoomablePlot from 'slidev-addon-ztautau/components/ZoomablePlot.vue'
</script>

# Stage C: retrained reduced layouts against the full layout, full hold half

<div class="st-fig h190"><ZoomablePlot src="/figures/ml-input-study/stage-c-layouts.svg" alt="classifier accuracy and pi-pi purity per year for the full, trim, lean+HAID and lean layouts" /></div>

<table class="num first-nw" style="margin-top:6px">
<thead><tr><th>Layout (channels)</th><th>Removed</th><th><LaTeX formula="\Delta" /> accuracy, all years</th><th><LaTeX formula="\Delta\,\pi\pi" /> purity</th><th>Data/MC <LaTeX formula="\chi^2/10" /> (v2 2.25)</th><th>Rule</th></tr></thead>
<tbody>
<tr><td>trim (208)</td><td>5 zero-loss blocks</td><td><LaTeX formula="-0.10\,\%" /></td><td><LaTeX formula="+2.2\,\%" /></td><td><LaTeX formula="2.88\ (+0.63\pm0.57)" /></td><td>fails <LaTeX formula="\chi^2" /> in 3 years</td></tr>
<tr><td>lean + HAID (188)</td><td>trim + RPROCO</td><td><LaTeX formula="+0.08\,\%" /></td><td><LaTeX formula="-1.4\,\%" /></td><td>2.12</td><td>fails purity narrowly</td></tr>
<tr class="hl"><td>lean (136)</td><td>trim + RPROCO + HAID</td><td><LaTeX formula="-0.81\,\%" /></td><td><LaTeX formula="-2.2\,\%" /></td><td>2.41</td><td>fails accuracy, purity</td></tr>
</tbody>
</table>

<div class="st-cols st-cols-2" style="margin-top:8px">
<div class="co warn"><b>Under the rule fixed in advance no layout passes</b>; the loss of lean is HAID, not RPROCO (lean + HAID recovers it). Simulation-only, one training seed per layout.</div>
<div class="co open"><b>The <LaTeX formula="\chi^2" /> test does not resolve differences below ~0.5</b> (data bootstrap SD 0.4–0.6); the <LaTeX formula="\pi\pi" /> purity moves with the working point while the <LaTeX formula="\pi\pi" /> AUC changes by <LaTeX formula="\le 0.0009" />.</div>
</div>

<div class="st-source">Source: stage-C findings and verdicts (2026-11-09), full hold half, v2 re-predicted on the same rows; 10.1 GPU node-hours</div>

<!--
artifacts/ml-input-review-20261108/stage-c/FINDINGS.md, results.csv, verdicts.json, eval/chi2_bootstrap.json (NERSC stagec-20261109; EveNet-Align b16de10 + the features.py `drop` option, committed as 206eafc on 2026-11-09). All-years accuracy %: v2 88.20, trim 88.10, lean 87.39, leanhaid 88.28; pipi purity % 64.02 / 66.22 / 61.87 / 62.67; chi2/10 2.25 / 2.88 / 2.41 / 2.12; pipi AUC 0.9931 / 0.9929 / 0.9922 / 0.9927. Verdicts: trim vs v2 fails chi2 in 1992 (+1.16, bootstrap SD 0.57), 1993 (+0.49, 0.42), 1995 (+0.19, 0.38), passes 1994; lean vs v2 fails every criterion every year (accuracy -0.79 / -0.79 / -0.83 / -0.80 %, pipi purity -1.89 / -2.38 / -2.16 / -2.21 %); leanhaid vs v2 fails pipi purity 1992-94 (-1.14 / -1.53 / -1.52), chi2 1993 (+0.79), passes 1995; lean vs trim -0.71 % accuracy (paired SE 0.018), leanhaid vs trim +0.18 %. Rule (REPORT.md stage C): accuracy within 0.5 % absolute, pipi purity within 1 %, chi2/10 not worse in any year. Best val loss: v2 0.4380 (ep 14), trim 0.4398 (9), lean 0.4567 (14), leanhaid 0.4381 (11). Resources: 13 one-node jobs, 10.1 GPU + 0.9 CPU node-hours (RUN_RECORD.md). Figure made by data/make_ml_input_study_figs.py from results.csv.
-->
