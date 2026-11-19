---
class: st pres
---

# Summary: the visible-mass excess comes from neutrals that are not selected photons

<div class="st-sub"><span class="tag data">data</span> calibrated run, 1992–1995, inclusive 1-prong/1-prong · statistical errors · diagnostic only</div>

<div class="tiles tiles-4">
<div class="tile data"><b>70.7 / 23</b><span>visible-mass <LaTeX formula="\chi^2" /> today; 23.0 / 23 without non-photon neutrals</span></div>
<div class="tile data"><b>49.7 % vs 41.8 %</b><span>events with a non-photon neutral, data vs MC</span></div>
<div class="tile data"><b>4.35 % vs 0.11 %</b><span><LaTeX formula="\mu\mu" /> events with a far HCAL cluster above 0.1 GeV, data vs MC</span></div>
<div class="tile sim"><b>11.6 %</b><span>of true <LaTeX formula="\rho" /> with no selected photon; they lose real <LaTeX formula="\pi^0" /> energy if no-record neutrals are dropped</span></div>
</div>

<table class="sm">
<thead><tr><th>Step</th><th>Finding</th></tr></thead>
<tbody>
<tr><td>Localisation</td><td>Tracks, angles and selected photons agree; failed HPC candidates (1.36) and no-record neutrals (1.28) are in excess</td></tr>
<tr><td>Detector origin</td><td>HCAL clusters far from tracks: data/MC 6.2 beyond 45 deg; also failed HPC candidates at every angle</td></tr>
<tr><td>Muon pairs</td><td>Far HCAL clusters in data, absent in MC; they predict the <LaTeX formula="\tau" /> excess beyond 45 deg (2234 vs 2103)</td></tr>
<tr><td>Variants</td><td>Dropping them fixes the mass; costs <LaTeX formula="\rho" /> with no selected photon and <LaTeX formula="K^0_L" /></td></tr>
<tr><td>Cone scan</td><td>Keeping no-record neutrals within 20 deg of the lead (B20): mass 43.1/23, <LaTeX formula="\rho" /> part 0 shift <LaTeX formula="-0.032" /> GeV, <LaTeX formula="K^0_L" /> <LaTeX formula="-0.10" /> GeV</td></tr>
<tr><td>Full run</td><td>B20 behind a switch (8eb8db5), closure exact; visible mass 70.7 to 43.7/23, <LaTeX formula="p_{\rm rad}/p_{\rm beam}" /> 186.8 to 58.2/40</td></tr>
<tr><td>C20 nominal</td><td>Owner chose C20 and a single object list; run on all years: visible mass 70.7 to 34.6/23, data/MC 1.0084 unchanged; nominal since 15c42f0</td></tr>
<tr><td>ML</td><td>Classifier retrained on C20 with four summary globals: data/MC AUC 0.5405 (V0) to 0.5267, <LaTeX formula="\rho" /> extra wrong legs 688 (C20) to 287; neutrino model retrained, branch-sign accuracy 0.7381 to 0.7357, target channels unchanged or marginally better; one seed</td></tr>
</tbody>
</table>

<div class="st-source">Source: A_summary.json, T5_mass_variants.csv, G_nongam_rate.csv, G_neutrals_status.csv, M4_prob_far_cluster.csv, M6_transfer.csv, R1_fractions.csv; out_cone/S1, S4, S6; fullrun/compare (paths in SOURCES.md).</div>
