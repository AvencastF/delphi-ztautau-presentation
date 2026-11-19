---
class: st pres
---

# First retraining on C20: better data/MC on every global measure, but lower purity in the <LaTeX formula="\rho" /> classes

<div class="st-sub"><span class="tag ml">ml</span> <span class="tag data">data</span> jobs 61535140 (training), 61537702 (prediction), 61538129 (evaluation) · all years · performance on the MC hold half · statistical errors</div>

<div class="st-cols st-cols-2">
<table class="sm num first-nw">
<thead><tr><th>Data against MC</th><th>V0</th><th>C20</th></tr></thead>
<tbody>
<tr class="hl"><td>ML channel yields <LaTeX formula="\chi^2" /> / 10</td><td>30.6</td><td>17.1</td></tr>
<tr><td>Score data-vs-MC AUC (null)</td><td>0.5405 (0.498)</td><td>0.5286 (0.501)</td></tr>
<tr><td>Readout yield <LaTeX formula="\chi^2" />/ndf</td><td>7.01</td><td>3.62</td></tr>
<tr><td><LaTeX formula="\pi\pi" /> data/MC</td><td><LaTeX formula="1.068\pm0.033" /></td><td><LaTeX formula="0.976\pm0.036" /></td></tr>
<tr><td><LaTeX formula="\mu\pi" /> data/MC</td><td>1.038</td><td>0.998</td></tr>
</tbody>
</table>
<table class="sm num first-nw">
<thead><tr><th>Classification (MC)</th><th>V0</th><th>C20</th></tr></thead>
<tbody>
<tr><td>Tau-channel accuracy</td><td>0.8789</td><td>0.8746</td></tr>
<tr><td><LaTeX formula="\rho\rho" /> purity / AUC</td><td>0.629 / 0.9718</td><td>0.580 / 0.9668</td></tr>
<tr><td><LaTeX formula="\pi\rho" /> purity / AUC</td><td>0.599 / 0.9744</td><td>0.581 / 0.9712</td></tr>
<tr><td><LaTeX formula="e\rho" /> / <LaTeX formula="\mu\rho" /> purity</td><td>0.773 / 0.789</td><td>0.745 / 0.765</td></tr>
<tr><td><LaTeX formula="\pi\pi" /> efficiency / purity</td><td>0.737 / 0.614</td><td>0.642 / 0.667</td></tr>
</tbody>
</table>
</div>

<div class="co open" style="margin-top:8px"><b>Seed</b>V0 seed twin (V0b): <LaTeX formula="\rho\rho" /> purity 0.603, AUC 0.9717. The AUC loss is outside that spread; the argmax purity is seed-sensitive.</div>

<div class="st-source">Source: tmp/ml_v2_inputs_20261118/eval_V0/all/summary.md, eval_c20/all/summary.md, eval_c20sum/compare.md; guide 2026-11-18 "classifier retrained on the C20 inputs" and first rho-purity entry (V0b).</div>
