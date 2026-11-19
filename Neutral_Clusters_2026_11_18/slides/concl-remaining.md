---
class: st pres dense
---

# Conclusion 3, what remains and how it can be addressed

<div class="st-sub"><span class="tag open">open</span> as of 19 November · proposed next steps, none started · each needs the owner's approval where it uses NERSC compute</div>

<table class="sm">
<thead><tr><th>Remaining problem</th><th>Size</th><th>Possible way to solve it</th></tr></thead>
<tbody>
<tr><td>Failed HPC candidates more frequent in data</td><td>data/MC 1.40 per event (0.202 vs 0.144), at every angle</td><td>keep them; correct the rate by origin and angle, or assign a systematic from the _F variation (C20 scan: visible mass 34.3 to 19.2)</td></tr>
<tr><td>Excess of no-record neutrals near the tracks</td><td>20–45 deg: 1891 observed, 604 noise; inside the 20 deg cone 0.0335 per event, 0.0049 noise</td><td>hadron-shower spread in DELSIM; HACCOR and HCNC differences</td></tr>
<tr class="hl"><td>Hemisphere-mass disagreement</td><td>classic <LaTeX formula="\rho" /> leg 89.6 / 18 under C20 (107.3 under B20); part 1 111.1 / 26 under C20</td><td>photon energy scale below 2 GeV; merged-<LaTeX formula="\pi^0" /> and conversion fractions</td></tr>
<tr><td>Year and point cases worse under C20</td><td><LaTeX formula="p_{\rm rad}" /> 1994 148.7 to 176.4 (one emptied bin); five smaller cases, 5–13 units</td><td>analyse the five smaller cases; 1993 89.4 GeV visible mass is fine under C20 (23.5)</td></tr>
<tr><td>Nominal launcher</td><td><span class="id">scripts/run_nominal.sh</span> failed at its first step in an allocation</td><td>fix the container call</td></tr>
<tr><td>Identification rows improved under C20</td><td>decision reason 73.6 to 68.2, hadron plus photon mass 62.4 to 56.1</td><td>separate the neutral rule from the code-56/57/58 fix</td></tr>
<tr><td>ML classifier</td><td>retrained with summary globals: 1-photon <LaTeX formula="\rho" /> purity 0.796 vs 0.804 (V0); neutrino model 93 of 200 epochs; one seed</td><td>second seed; separate the three input changes; full neutrino schedule (slides 107–119)</td></tr>
<tr><td>Spin safety</td><td>not tested</td><td>truth-level polarisation reweighting: efficiency ratio flat in the polarimeter variables</td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:8px"><b>Status</b>C20 is the nominal (15c42f0), run on all years. The variation with every neutral is kept for systematics. B20 numbers in this note are for the earlier candidate.</div>

<div class="st-source">Source: T1_rate_status_origin.csv; M6_transfer.csv; out_cone S4, S5, S6; fullrun/report_c20 (chi2_year_point, ranked_chi2_all_years); out_cone S4 (C20_F visible mass 19.2); OBJECT_DEFINITION_PROPOSAL.md Sections 7–8.</div>
