---
class: st pres dense
---

# Owner decisions and implementation: four summary columns, eight classifier globals, discrete inputs not normalised

<div class="st-sub"><span class="tag decision">owner decisions</span> 18 November · tau_analysis a2c9254 and EveNet-Align 56afa5c, both pushed and deployed</div>

<div class="st-cols st-cols-2">
<table class="sm">
<thead><tr><th>Decision</th><th>Content</th></tr></thead>
<tbody>
<tr><td>Summary variables, not tokens</td><td>per hemisphere: removed-neutral energy and count in a 10 deg cone; energy in a 20 deg cone with <LaTeX formula="E>0.3" /> GeV; conversion-photon count</td></tr>
<tr><td>Where</td><td>computed in tau_analysis at object level; eight per-leg globals in the converter</td></tr>
<tr><td>Discrete inputs</td><td>"for this bit or integer features, we don't normalize"</td></tr>
<tr><td>One-hot</td><td><span class="id">ELID.tag</span> and <span class="id">Dedx.quality</span>, one channel per value</td></tr>
<tr><td>Training</td><td>25 epochs, early stopping patience 5</td></tr>
<tr><td>Converter rule</td><td>its own sub-GeV neutral rule dropped</td></tr>
</tbody>
</table>
<table class="sm">
<thead><tr><th>Implementation</th><th>Result</th></tr></thead>
<tbody>
<tr class="hl"><td>Closure of the new columns</td><td>0 disagreements in 505,054 hemispheres (121,792 data, 383,262 MC)</td></tr>
<tr><td>Non-zero cone-10 energy</td><td>20.9 % data, 20.6 % MC</td></tr>
<tr><td>Selection</td><td>yields byte-identical to the C20 run</td></tr>
<tr><td>Model inputs</td><td>144 per-particle channels, 98 conditions; 7-slot token and PET unchanged</td></tr>
<tr><td>Rerun</td><td><span class="id">all-years-nominal-c20sum-20261118</span></td></tr>
</tbody>
</table>
</div>

<div class="st-source">Source: guide 2026-11-18 entries "owner direction, summary variables", "owner decisions, four summary variables", "summary variables committed and deployed", "nominal rerun with summary columns verified".</div>
