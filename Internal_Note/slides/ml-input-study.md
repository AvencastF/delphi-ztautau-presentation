---
class: st pres
---

# ML inputs revisited (2026-11-08/09): which of the 255 channels earn their place?

<div class="st-sub">Measure each input block's importance and its data/simulation mismatch together, then decide.</div>

<div class="st-cols st-cols-3">
<div class="kv"><h3>A · Mismodelling</h3><dl><dt>What</dt><dd>every input channel, data vs simulation, per year, on the calibrated v3 skim</dd><dt>Score</dt><dd>KS distance; availability; width ratio</dd></dl></div>
<div class="kv"><h3>B · Importance</h3><dl><dt>What</dt><dd>remove one block at a time at inference (masked or permuted), no retraining</dd><dt>Score</dt><dd>accuracy loss on the hold half; data/MC yield <LaTeX formula="\chi^2" /></dd></dl></div>
<div class="kv"><h3>C · Retrain</h3><dl><dt>What</dt><dd>three reduced layouts, same schedule and seed, full hold half</dd><dt>Rule</dt><dd>fixed in advance: accuracy, <LaTeX formula="\pi\pi" /> purity, <LaTeX formula="\chi^2" /></dd></dl></div>
</div>

<div class="tiles tiles-3" style="margin-top:12px">
<div class="tile ml"><b>255 + 82</b><span>per-particle channels + event conditions of the baseline</span></div>
<div class="tile ml"><b>0.882</b><span>baseline classifier accuracy, all years, hold half; v1 0.880</span></div>
<div class="tile ml"><b>20 blocks</b><span>removed one at a time in stage B</span></div>
</div>

<div class="co decision"><b>Baseline first</b> Retrained on the calibrated skim (v2); every number is hold half only.</div>

<div class="st-source">Source: input review and study proposal (2026-11-08), baseline run record (2026-11-08), conclusion (2026-11-09)</div>

<!--
artifacts/ml-input-review-20261108/REPORT.md (sections 1, 3, 4: the 13 blocks, the lean hypothesis, stages A-C and the acceptance rule); artifacts/ml-all-years-v2-20261108/RUN_RECORD.md (v2 conversion converter-all-years-v2.yaml at EveNet-Align 17bb557: 255 sequential channels, 82 conditions; erad removed, EMNC energy_sum charged only, cone photons on delphi_98160; classifier best val 0.4380 epoch 14, neutrino epoch 77 val 0.2316); stage-c/results.csv v2 all-years accuracy 0.8820 (full hold half); v1 0.880 from stage-b/importance.csv baseline 0.879867 on the stage-B subset vs the 2026-10-27 record 0.875-0.887 per year. Stage B groups: stage-b/groups.yaml (19 groups + all_pid). The v2 baseline was retrained because the v1 models were trained on the uncalibrated all-years-rq-20261026 skim (REPORT.md prerequisites).
-->
