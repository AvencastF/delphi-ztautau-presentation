---
class: st pres
---

# Validation loss: C20 stays about 0.04 above V0; summary globals close about half of the gap

<div class="st-sub"><span class="tag ml">ml</span> V0 and C20 points from the training logs; the C20 log copy ends at epoch 12 (training was running); C20 + summary globals from the values recorded in the guide</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:320px"><ZoomablePlot src="/figures/ml_loss.png" alt="validation loss per epoch for V0, C20 and C20 with summary globals" /></div>
<table class="sm num first-nw">
<thead><tr><th>Best validation loss</th><th>Epoch</th><th>Value</th></tr></thead>
<tbody>
<tr><td>V0</td><td>12</td><td>0.4462</td></tr>
<tr><td>C20</td><td>15</td><td>0.4886</td></tr>
<tr><td>C20 + summary globals</td><td>18</td><td>0.4673</td></tr>
</tbody>
</table>
</div>

<div class="co warn" style="margin-top:6px"><b>Logging artefact</b>The train loss in the table is the last step of each epoch: 867 events per rank in V0, 3 in C20, so 1.793 at epoch 0. The mean per step follows V0's shape about 0.035 higher.</div>

<div class="st-source">Source: tmp/ml_v2_inputs_20261118/loss_diagnosis/v0.log, new.log (checkpoint names; figure drawn); guide 2026-11-18 diagnosis entry and c20sum entry (epochs 4, 10, 13–21; best 0.4673).</div>
