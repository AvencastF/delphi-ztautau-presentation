---
class: st pres
---

<script setup>
import ZoomablePlot from 'slidev-addon-ztautau/components/ZoomablePlot.vue'
</script>

# Stage A: the RICH is a simulation-only input in 1992–1993

<div class="st-fig" style="height:205px"><ZoomablePlot src="/figures/ml-input-study/stage-a/sDST_HAID_HadronID.liquid_expected_photons.charged.png" alt="HAID liquid expected photons, charged particles, all years and per year, data vs simulation" /></div>
<div class="st-cap">HAID expected liquid-radiator photons per charged particle: all years, then 1992–1995. Points data, filled simulation.</div>

<div class="st-cols st-cols-2" style="margin-top:8px">
<div>
<div class="co warn"><b>1992–1993</b> Data at zero for 99–100 % of tracks; simulation has 5–21 photons. The record exists in both, so the availability flag says nothing.</div>
<div class="co warn"><b>1995</b> Shifted and 2.6<LaTeX formula="\times" /> broader than simulation; only 1994 is close (KS 0.11).</div>
</div>
<div>
<div class="co open"><b>Same pattern</b> RPROCO quality flag (KS 0.48 / 0.59 / 0.04 / 0.26). dE/dx response off in every year (KS 0.06–0.07).</div>
<div class="co ok"><b>Kinematics, calorimeter sums</b> Agree at the few-percent level in every year.</div>
</div>
</div>

<div class="st-source">Source: stage-A per-year input audit of the v3 skim (2026-11-08), findings and mismodelling table; DELPHI <LaTeX formula="\tau" /> papers did not use the RICH</div>

<!--
artifacts/ml-input-review-20261108/stage-a/FINDINGS.md section 2 and mismodelling.csv (NERSC input-audit-v3-20261108, job 61003745, EveNet-Align 388fab5 Ztautau/scripts/input_audit_full.py; per-file row fractions exact). x.sDST_HAID_HadronID.liquid_expected_photons|charged: KS 0.721 / 0.834 / 0.108 / 0.341 (1992-1995), off10 0.99 / 1.00 / 0.97 / 0.96, avail data = MC = 1.000 in every year, 1992 width ratio 3.16 median shift -3.11, 1995 width 2.58 median -0.41 (FINDINGS: "shifted and broader"); 1992 N_data 36,199. RPROCO quality_flag bit00 KS 0.48 / 0.59 / 0.04 / 0.26. BBDXGET response KS 0.056 / 0.058 / 0.072 / 0.057 (importance.csv stageA column per year for bbdxget). "Kinematics ... few percent": FINDINGS section 3 (track momentum, calorimeter sums KS <= 0.02-0.05). Reference: EPJ C14 (2000) and EPJ C10 (1999) state the RICH was not used in the DELPHI tau polarisation analyses (REPORT.md section 2b, [POL], [HBR]). Figure copied unchanged from EveNet-Align workspace/ztautau/input-audit-v3/plots (local copy of the NERSC run; the NERSC copy was deleted on 2026-11-09).
-->
