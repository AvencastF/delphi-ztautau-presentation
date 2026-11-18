---
class: st pres
---

# In part 0, most dropped energy is real <LaTeX formula="\pi^0" /> energy; by count the matched fraction is lower

<div class="st-sub"><span class="tag sim">sim</span> true <LaTeX formula="\rho" /> hemispheres · dropped object matched to a generator <LaTeX formula="\pi^0" /> photon within 3 deg · fake-match rate below 1 % in parts 0–2 · solid bars: energy fraction, hatched: count fraction</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:320px"><ZoomablePlot src="/figures/rho_matched.png" alt="fraction of dropped objects matched to generator pi0 photons, by part and object kind, energy and count" /></div>
<table class="sm num first-nw">
<thead><tr><th>Part, object</th><th>Objects</th><th>Count</th><th>Energy</th></tr></thead>
<tbody>
<tr class="hl"><td>0, HCAL-only</td><td>2,754</td><td>41 %</td><td>64 %</td></tr>
<tr class="hl"><td>0, other no-record</td><td>2,089</td><td>61 %</td><td>84 %</td></tr>
<tr class="hl"><td>0, failed HPC</td><td>1,167</td><td>72 %</td><td>75 %</td></tr>
<tr><td>1, HCAL-only</td><td>6,691</td><td>23 %</td><td>42 %</td></tr>
<tr><td>1, failed HPC</td><td>3,014</td><td>54 %</td><td>55 %</td></tr>
<tr><td>2, HCAL-only</td><td>2,949</td><td>16 %</td><td>35 %</td></tr>
<tr><td>2, failed HPC</td><td>1,340</td><td>34 %</td><td>37 %</td></tr>
</tbody>
</table>
</div>

<div class="co warn" style="margin-top:6px"><b>Read with care</b>Energy fractions exceed count fractions, so matched objects carry more energy on average than unmatched ones. By count, most dropped HCAL-only objects in parts 1 and 2 are not matched. Failed HPC candidates are often real photons.</div>

<div class="st-source">Source: visible_mass_20261117/variants/out_rho/R4_dropped_object_truth.csv (mode rho, cone_deg 3; frac_matched, energy_frac_matched, frac_fake).</div>
