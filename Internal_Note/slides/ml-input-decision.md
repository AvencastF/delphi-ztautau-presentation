---
class: st pres
---

# Decision (2026-11-09): the lean layout, 136 of 255 channels, is the nominal input

<div class="st-sub">Owner criterion: a loss below 5 % is acceptable for inputs we can defend.</div>

<div class="st-cols st-cols-2">
<div>
<div class="co decision"><b>Removed</b> HAID, RPROCO, xsDST HCAL, SSTC, MUID <LaTeX formula="\chi^2" />/hits, AABTAG, VD/ID bits.</div>
<div class="co ok"><b>Kept</b> Kinematics, dE/dx, ELID, EMNC, HCNC, cone photons, lifetime and event globals.</div>
</div>
<div>
<div class="co warn"><b>Cost</b> <LaTeX formula="-0.8\,\%" /> accuracy every year, <LaTeX formula="-2\,\%" /> <LaTeX formula="\pi\pi" /> purity; one seed.</div>
<div class="co open"><b>Not shown</b> A measured data/MC gain.</div>
</div>
</div>

<div class="tiles tiles-3" style="margin-top:10px">
<div class="tile ml"><b>1 config per step</b><span>old layouts in git history</span></div>
<div class="tile ml"><b>0 GB</b><span>old ML outputs deleted</span></div>
<div class="tile ml"><b>next</b><span>retrain the full pipeline</span></div>
</div>

<div class="st-source">Source: conclusion of the input study and the project guide entries of 2026-11-09; EveNet-Align 206eafc</div>

<!--
artifacts/ml-input-review-20261108/CONCLUSION.md (owner decision 2026-11-09, "performance losses below 5 % are acceptable when they buy better-justified inputs"); docs/PROJECT_GUIDE.md entries "2026-11-09 - ML input study concluded" and "ML configs consolidated, superseded ML outputs deleted". Lean = v2 minus HAID 52, RPROCO 20, xsDST_HCAL 16, SSTC 10, MUID refit_chi2 + hit_pattern 11, AABTAG 8, VD/ID DetectorMask bits 2 = 136 channels, 82 conditions unchanged (stage-c/layouts.md). Cost from stage-c/verdicts.json lean vs v2: accuracy -0.79 / -0.79 / -0.83 / -0.80 % per year, -0.81 % all; pipi purity -2.2 % all years. Stage-C agent's recommendation under the literal rule was to keep v2 (stage-c FINDINGS.md); the owner relaxed the criterion. Configs: EveNet-Align 206eafc Ztautau/configs/{converter,predict,evaluate,evaluate-neutrino,train-classification,train-neutrino}.yaml; the former 1994 config is Ztautau/tests/fixtures/converter-full-layout.yaml. Deleted on NERSC 2026-11-09: ml-runs/* (all conversions and checkpoints: 1994 v1-v5, all-years v1/v2/trim/lean/leanhaid, ablation, stage C, audits), the 1994 skim-cls-nu* prediction outputs, the ML chain/train/predict/eval scripts and logs (owner request; about 385 GB). Not done: lean neutrino retrain, repeated seeds, dE/dx / MUID / impact-parameter calibrations (open calibration tasks). The lean+HAID neutrino head retrained in stage C was at least as good as v2 at 10 diffusion steps (branch accuracy 0.734 -> 0.739, median angles 1-4 % smaller) but reached epoch 98 vs 78 in the same allocation, so the comparison is confounded by training length (stage-c/nu_results.csv, FINDINGS.md).
-->
