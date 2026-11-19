---
class: st pres dense
---

# Where the loss is: events whose token list changed, mostly those that lost only neutrals; decays with two or three <LaTeX formula="\pi^0" /> leak into the <LaTeX formula="\rho" /> classes

<div class="st-sub"><span class="tag ml">ml</span> <span class="tag sim">sim</span> job 61539387 · 2,645,406 hold events matched by identity between V0 and C20 · total accuracy change <LaTeX formula="-0.0216" /></div>

<div class="st-cols st-cols-2">
<table class="sm num first-nw">
<thead><tr><th>What changed in the token list</th><th>Share</th><th>Accuracy V0 to C20</th></tr></thead>
<tbody>
<tr><td>Identical list</td><td>48.2 %</td><td>0.821 to 0.823</td></tr>
<tr class="hl"><td>Lost neutrals only</td><td>26.8 %</td><td>0.774 to 0.727</td></tr>
<tr><td>Lost a conversion-tagged track</td><td>10.4 %</td><td>0.759 to 0.719</td></tr>
<tr><td>Same, plus gained a token</td><td>3.7 %</td><td>0.746 to 0.723</td></tr>
<tr><td>Lost charged and neutral</td><td>3.5 %</td><td>0.710 to 0.609</td></tr>
<tr><td>Lost charged only</td><td>3.2 %</td><td>0.718 to 0.675</td></tr>
<tr><td>Gained only</td><td>2.3 %</td><td>0.739 to 0.757</td></tr>
</tbody>
</table>
<table class="sm num first-nw">
<thead><tr><th>Called the <LaTeX formula="\rho" /> class</th><th>V0</th><th>C20</th></tr></thead>
<tbody>
<tr><td><LaTeX formula="(\pi2\pi^0)+\rho" /> as <LaTeX formula="\rho\rho" /></td><td>0.380</td><td>0.447</td></tr>
<tr><td><LaTeX formula="(\pi2\pi^0)+\mu" /> as <LaTeX formula="\mu\rho" /></td><td>0.394</td><td>0.451</td></tr>
<tr><td><LaTeX formula="(\pi2\pi^0)+e" /> as <LaTeX formula="e\rho" /></td><td>0.418</td><td>0.460</td></tr>
<tr><td><LaTeX formula="(\pi3\pi^0)+\rho" /> as <LaTeX formula="\rho\rho" /></td><td>0.172</td><td>0.249</td></tr>
<tr><td>True <LaTeX formula="\pi\pi" /> as <LaTeX formula="\pi\rho" /></td><td>0.144</td><td>0.207</td></tr>
<tr><td>True <LaTeX formula="\rho\rho" /> as <LaTeX formula="\rho\rho" /></td><td>0.810</td><td>0.816</td></tr>
</tbody>
</table>
</div>

<div class="co ok" style="margin-top:8px"><b>Reading</b>No loss where the list is identical, so calibration and the run rule are not the cause. Contribution of the neutral-only group: <LaTeX formula="-0.0124" /> of <LaTeX formula="-0.0216" />.</div>

<div class="st-source">Source: tmp/ml_v2_inputs_20261118/rho_study/out/rho_study.json; guide 2026-11-18 "rho purity loss of the C20 classifier, full matched study".</div>
