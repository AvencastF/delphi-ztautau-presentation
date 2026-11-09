---
class: st pres
---

<script setup>
import ZoomablePlot from 'slidev-addon-ztautau/components/ZoomablePlot.vue'
</script>

# Stage B: what the classifier loses when a block is removed at inference

<div class="st-cols st-cols-2" style="grid-template-columns: 1.25fr 1fr">
<div>
<div class="st-fig h300"><ZoomablePlot src="/figures/ml-input-study/stage-b-importance.svg" alt="classifier accuracy loss per input group when masked, with permutation cross-check, coloured by stage-A mismodelling" /></div>
<div class="st-cap">Accuracy loss per block, all years, hold half of a 5 % subset. Bars masked, diamonds permuted; colour = stage-A worst-year KS.</div>
</div>
<div>
<div class="co ok"><b>Zero loss, so droppable</b> xsDST HCAL, SSTC, MUID <LaTeX formula="\chi^2" />/hit pattern, AABTAG, VD/ID bits: <LaTeX formula="\le 0.2\,\%" /> each.</div>
<div class="co warn"><b>Large loss, keep</b> kinematics 39 %, dE/dx 24 % (6 % permuted), EMNC energy 15 %, ELID 17 %. ELID and HCNC layers were "likely drop" in the review: wrong.</div>
<div class="co open"><b>HAID</b> 6.8 % loss, the same in every year, although 1992–93 data cannot supply it.</div>
<div class="co ok"><b>Neutrino head</b> Only kinematics, lifetime and event globals matter (<LaTeX formula="0.6" />–<LaTeX formula="1.6^\circ" />); no PID block moves it by more than <LaTeX formula="0.1^\circ" />.</div>
</div>
</div>

<div class="st-source">Source: stage-B ablation of the v2 baselines (2026-11-08), importance table and findings; masking under-estimates the loss a retrained model would show</div>

<!--
artifacts/ml-input-review-20261108/stage-b/importance.csv and FINDINGS.md (NERSC ablation-v2-20261108, jobs 61010615 prediction 2:35 GPU, 61015142 / 61017585 CPU evaluation, 61017128 permutation; EveNet-Align b16de10 predict.py `ablate:` option, seed 20261108). Baseline all-years accuracy 0.879867, pipi purity 0.641. Masked accuracy loss (all years): track_kin 0.393 (permute), bbdxget 0.242 (perm 0.064), emnc_energy_sum 0.145 (perm 0.188), elid 0.171 (perm 0.094), emnc_core 0.075 (perm 0.107), haid 0.068 (perm 0.058; per year 0.077 / 0.065 / 0.064 / 0.068), event_kin 0.028, track_params 0.028, hcnc_core 0.024, hcnc_layers 0.021 (perm 0.072), cone_photons 0.020, muid_rawword 0.009 (perm 0.029), rproco 0.0036 (perm 0.0094), muid_chi2_hitpattern 0.0020, sstc 0.0019, vd_id_bits 0.0013, xsdst_hcal 0.0005, lifetime 0.0004, aabtag 0.0002, all_pid 0.787. Neutrino: track_kin median +1.25 / +1.19 / +1.49 / +1.63 deg (e, mu, pi, rho), lifetime +0.79 / +0.78 / +1.00 / +0.59 and branch accuracy 0.721 -> 0.578, event_kin +0.82 / +0.79 / +1.13 / +0.71; every PID group <= 0.10 deg (haid pi +0.10 the largest); vd_id_bits <= 0.005 deg. Subset: ~5.5 % of every (year, point) Z_tautau shard + all data and backgrounds, MC scaled per year (stage-b/RUN_RECORD.md). Figure made by data/make_ml_input_study_figs.py from importance.csv.
-->
