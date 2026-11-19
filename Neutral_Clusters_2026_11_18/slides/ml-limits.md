---
class: st pres
---

# Limits and open points of the ML step

<div class="st-sub"><span class="tag open">open</span> as of 19 November · the owner's decisions are recorded; nothing beyond them is proposed here</div>

<table>
<thead><tr><th>Item</th><th>Detail</th></tr></thead>
<tbody>
<tr><td>One seed</td><td>V0 and V0b differ by 0.026 in <LaTeX formula="\rho\rho" /> purity</td></tr>
<tr><td>Three changes together</td><td>summary globals, discrete-input transforms and two one-hot encodings not separated</td></tr>
<tr><td>Per-year data/MC AUC</td><td>1995: 0.528 against 0.518 for the C20 classifier, not investigated</td></tr>
<tr><td>Readout yield <LaTeX formula="\chi^2" />/ndf</td><td>5.52 against 3.62 for the C20 classifier</td></tr>
<tr><td>Reference</td><td>V0 trained on uncalibrated v1 inputs with the old run rule</td></tr>
<tr><td>Residual</td><td>0.8 points of <LaTeX formula="\rho" /> purity in the 1-photon part</td></tr>
<tr><td>Neutrino model</td><td>93 of 200 epochs (time limit), compared with the 2026-11-09 reference only; open: full 200-epoch schedule, second seed, spin check, joint fit rerun</td></tr>
<tr><td>Nominal launcher</td><td><span class="id">scripts/run_nominal.sh</span> failed at its first step (container database error); fallback used; defect to fix</td></tr>
<tr><td>Operations</td><td>a production allocation held by a foreground ssh session was lost at merge; resumed detached</td></tr>
</tbody>
</table>

<div class="st-source">Source: guide 2026-11-18 entries "summary variables committed and deployed" (jobs 61542582, 61542634, 61543883), "classifier with summary globals"; 2026-11-19 neutrino entries; eval_c20sum/compare.md.</div>
