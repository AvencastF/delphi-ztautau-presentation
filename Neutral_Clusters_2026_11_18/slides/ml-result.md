---
class: st pres dense
---

# Three models: the summary globals recover most of the <LaTeX formula="\rho" />-class loss and keep data/MC as good as or better than the C20 classifier

<div class="st-sub"><span class="tag ml">ml</span> <span class="tag data">data</span> chain 61544889 (conversion), 61545289 (training, 25 epochs, best epoch 18), 61548134 (evaluation) · EveNet-Align 56afa5c · one seed</div>

<div class="st-cols st-cols-2">
<table class="sm num first-nw">
<thead><tr><th>Data against MC</th><th>V0</th><th>C20</th><th>New</th></tr></thead>
<tbody>
<tr class="hl"><td>Score data-vs-MC AUC</td><td>0.5405</td><td>0.5286</td><td>0.5267</td></tr>
<tr><td>Null AUC</td><td>0.4978</td><td>0.5007</td><td>0.5025</td></tr>
<tr class="hl"><td>ML channel yields <LaTeX formula="\chi^2" /> / 10</td><td>30.6</td><td>17.1</td><td>14.2</td></tr>
<tr><td>Readout yield <LaTeX formula="\chi^2" />/ndf</td><td>7.01</td><td>3.62</td><td>5.52</td></tr>
<tr><td><LaTeX formula="\rho\rho" /> data/MC</td><td><LaTeX formula="1.000\pm0.012" /></td><td><LaTeX formula="1.006\pm0.012" /></td><td><LaTeX formula="1.013\pm0.012" /></td></tr>
<tr><td><LaTeX formula="\pi\pi" /> data/MC</td><td><LaTeX formula="1.068\pm0.033" /></td><td><LaTeX formula="0.976\pm0.036" /></td><td><LaTeX formula="0.986\pm0.033" /></td></tr>
</tbody>
</table>
<table class="sm num first-nw">
<thead><tr><th>Classification (MC)</th><th>V0</th><th>C20</th><th>New</th></tr></thead>
<tbody>
<tr><td>Tau-channel accuracy</td><td>0.8789</td><td>0.8746</td><td>0.8770</td></tr>
<tr><td>AUC <LaTeX formula="\rho\rho" /></td><td>0.9718</td><td>0.9668</td><td>0.9690</td></tr>
<tr><td>AUC <LaTeX formula="\pi\rho" /></td><td>0.9744</td><td>0.9712</td><td>0.9728</td></tr>
<tr><td>AUC others</td><td>0.9192</td><td>0.9040</td><td>0.9160</td></tr>
<tr><td>Purity <LaTeX formula="\rho\rho" /></td><td>0.629</td><td>0.580</td><td>0.595</td></tr>
<tr><td>Purity <LaTeX formula="\pi\rho" /></td><td>0.599</td><td>0.581</td><td>0.608</td></tr>
<tr><td><LaTeX formula="\pi\pi" /> efficiency / purity</td><td>0.737 / 0.614</td><td>0.642 / 0.667</td><td>0.710 / 0.643</td></tr>
</tbody>
</table>
</div>

<div class="st-source">Source: tmp/ml_v2_inputs_20261118/eval_c20sum/compare.md (AUC, readout, class AUCs); eval_V0, eval_c20, eval_c20sum all/summary.md (per-channel rows, accuracy, yields chi2).</div>
