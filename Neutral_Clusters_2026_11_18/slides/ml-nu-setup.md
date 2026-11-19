---
class: st pres dense
---

# Neutrino model on the new inputs: the 2026-11-09 configuration, one 4 h allocation, ended by the time limit

<div class="st-sub"><span class="tag ml">ml</span> owner: "please go ahead and prepare it, then run the GPU job"; prediction and evaluation approved · EveNet-Align 6750f42 · one seed</div>

<table class="sm first-nw">
<thead><tr><th></th><th>2026-11-09 reference</th><th>New (c20sum inputs)</th></tr></thead>
<tbody>
<tr><td>Inputs</td><td>v3 skim, 136 per-particle channels, 82 conditions, old good-run rule</td><td>same as the classifier: 144 channels, 98 conditions</td></tr>
<tr><td>Configuration</td><td>200 epochs, patience 20, top 10 by val/loss</td><td>identical apart from paths</td></tr>
<tr><td>Training</td><td>job 61039586, 1 node, 4 A100, 4:00, time limit</td><td>job 61549776, 1 node, 4 A100, 4:00, time limit</td></tr>
<tr class="hl"><td>Epochs trained</td><td>94</td><td>93</td></tr>
<tr class="hl"><td>Best val/loss</td><td>0.2253 at epoch 90</td><td>0.2266 at epoch 92</td></tr>
<tr><td>Prediction</td><td>job 61050578</td><td>job 61556327, 45 min; classifier epoch 18, neutrino epoch 92</td></tr>
<tr><td>Channel used</td><td colspan="2">the classifier's channel (label cls); ema true, samples 1, steps 10</td></tr>
<tr><td>Evaluation</td><td>job 61077292, older evaluator</td><td>CPU interactive, 48 min</td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:8px"><b>Time limit</b>About 8.5 h are needed for 200 epochs; both runs stopped near epoch 93.</div>

<div class="st-source">Source: guide 2026-11-19 entries "neutrino model on the c20sum inputs: preparation and training start" and "... result against the 2026-11-09 model".</div>
