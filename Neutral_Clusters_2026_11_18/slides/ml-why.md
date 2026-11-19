---
class: st pres
---

# ML on the new inputs: the classifier was retrained because the object level removed about a quarter of its tokens

<div class="st-sub"><span class="tag ml">ml</span> owner decisions 18 November: drop the converter's own neutral rule; convert the C20 skim, retrain the classifier first, the neutrino model only if the result looks reasonable</div>

<table class="sm num first-nw">
<thead><tr><th>Input change (train shard unless stated)</th><th>V0</th><th>C20</th></tr></thead>
<tbody>
<tr class="hl"><td>Tokens per event, train shard</td><td>4.94</td><td>3.81</td></tr>
<tr><td>Tokens per event, data shard</td><td>5.14</td><td>3.92</td></tr>
<tr><td>Tokens with a nonzero conversion tag (of ELID-available)</td><td>3,872 of 33,973</td><td>0 of 26,522</td></tr>
<tr><td>Displaced tracks, <LaTeX formula="|d_0|>5" /></td><td>6,091 of 34,167</td><td>97 of 26,584</td></tr>
<tr><td>Normalisation std: conversion tag</td><td>0.730</td><td>0.00162</td></tr>
<tr><td>Normalisation std: track <LaTeX formula="d_0" /> / <LaTeX formula="z_0" /></td><td>136.9 / 196.1</td><td>0.573 / 1.615</td></tr>
<tr><td>Conversion: train / hold / predict rows</td><td>2,660,767 / 2,661,632 / 70,797</td><td>2,661,563 / 2,662,192 / 67,463</td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:10px"><b>Not C20 alone</b>V0 was trained on uncalibrated v1 inputs with the old good-run rule. The comparison is the bundle: calibration, P1, object level, C20, converter rule off.</div>

<div class="st-source">Source: guide 2026-11-18 entries "owner decisions for the ML step", "ML step on the C20 skim started" (conversion job 61534727) and "classification training on C20 inputs ... diagnosis".</div>
