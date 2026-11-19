---
class: st pres dense
---

# Open items with C20 as the nominal: ML classifier follow-up, neutrino model, launcher, spin check, and measured problems

<div class="st-sub"><span class="tag open">open</span> as of 19 November, after jobs 61522592 to 61556327 · numbers from this note</div>

<table class="sm">
<thead><tr><th>Item</th><th>Size</th><th>Next step</th></tr></thead>
<tbody>
<tr class="hl"><td>ML classifier with summary globals</td><td>one seed; three input changes together; 1995 AUC 0.528 vs 0.518; readout 5.52 vs 3.62</td><td>second seed, separation of the changes</td></tr>
<tr class="hl"><td>Neutrino model</td><td>retrained, 93 of 200 epochs (time limit); one seed; reference comparison only</td><td>full 200-epoch schedule, second seed, spin check, joint fit rerun</td></tr>
<tr><td>Nominal launcher</td><td>failed at its first step (container database error)</td><td>fix; fallback commands used</td></tr>
<tr><td>Spin check</td><td>none; polarimeter vector not evaluated in the <LaTeX formula="\rho" /> pass</td><td>validation steps 4 and 6; joint fit rerun</td></tr>
<tr><td>Year and point cases worse under C20</td><td>five cases, 5–13 units, not analysed (<LaTeX formula="p_{\rm rad}" /> 1994 explained)</td><td>bin-level look at each</td></tr>
<tr><td>Stale tests</td><td><span class="id">check_exclusive_plot</span>, <span class="id">check_preselection_collection</span></td><td>update or retire</td></tr>
<tr><td>Identification rows improved</td><td>not separated between the neutral rule and the code fix</td><td>run with the fix and <span class="id">mode: all</span></td></tr>
<tr><td>Malformed neutrals dropped by the rule</td><td>rate not counted</td><td>count in the C20 skims</td></tr>
<tr><td>Failed HPC candidate rate</td><td>data/MC 1.40 per event</td><td>rate correction, or _F as a systematic</td></tr>
<tr><td>Hemisphere-mass disagreement</td><td>C20 scan: part 1 111.1 / 26; part 3+ 74.9 (43.6 today)</td><td>photon scale below 2 GeV; merged-<LaTeX formula="\pi^0" /> and conversion fractions</td></tr>
</tbody>
</table>

<div class="st-source">Source: OBJECT_DEFINITION_PROPOSAL.md Section 6; T1_rate_status_origin.csv; M6_transfer.csv; R3_hemi_mass_datamc.csv; V2_summary_rate_all.csv; V4_classes.csv; out_cone S0, S4, S5; fullrun/report_c20; ml_v2_inputs_20261118 (evidence, eval_c20sum, eval_c20sum_nu); guide 2026-11-18 nominal and 2026-11-19 neutrino entries.</div>
