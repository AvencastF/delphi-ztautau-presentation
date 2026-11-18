---
class: st pres
---

# HCAL clusters: data/MC 1.0 within 10 deg of a track, rising to 6.2 beyond 45 deg

<div class="st-sub"><span class="tag data">data</span> origin job 61493908 · calibrated run, full statistics · non-photon neutrals per event vs angle to the nearest charged track · statistical errors</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:340px"><ZoomablePlot src="/figures/origin_angle.png" alt="data/MC of non-photon neutrals per event versus angle to the nearest track, by detector origin, log scale" /></div>
<div>
<table class="sm num first-nw">
<thead><tr><th>HCAL, angle [deg]</th><th>Data</th><th>Data / MC</th></tr></thead>
<tbody>
<tr><td>0–2</td><td>2525</td><td><LaTeX formula="1.09\pm0.02" /></td></tr>
<tr><td>2–5</td><td>4615</td><td><LaTeX formula="0.97\pm0.01" /></td></tr>
<tr><td>5–10</td><td>5168</td><td><LaTeX formula="1.00\pm0.01" /></td></tr>
<tr><td>10–20</td><td>9178</td><td><LaTeX formula="1.25\pm0.01" /></td></tr>
<tr><td>20–45</td><td>4085</td><td><LaTeX formula="1.84\pm0.03" /></td></tr>
<tr class="hl"><td>45–180</td><td>2425</td><td><LaTeX formula="6.16\pm0.14" /></td></tr>
</tbody>
</table>
<div class="co warn"><b>HPC failed</b>1.22–1.69 at every angle, also next to the track. Lead–HPC association data/MC 0.967 and 0.926 per hemisphere: unattached track showers explain at most a modest part.</div>
</div>
</div>

<div class="st-source">Source: visible_mass_20261117/origin/out/T2_rate_nongam_origin_nearest_any_track.csv (figure and table), T2_lead_hpc_association.csv.</div>

<!--
Beyond 45 deg: 2425 data neutrals against about 394 expected from MC (guide; 2425 / 6.16). HPC failed by angle 1.244, 1.267, 1.334, 1.215, 1.484, 1.686. The guide quotes the lead-state split (2-10 deg: 1.30-1.40 without lead HPC association, 1.22-1.25 with) from T2_rate_nongam_origin_leadstate_angle.csv.
-->
