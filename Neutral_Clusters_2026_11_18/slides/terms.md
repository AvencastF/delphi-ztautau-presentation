---
class: st pres
---

# Words used in this note, each defined once

<div class="st-sub">Definitions follow the object-definition proposal of 18 November and the analysis code (tau_analysis bd064ef)</div>

<table>
<thead><tr><th>Term</th><th>Meaning</th></tr></thead>
<tbody>
<tr><td><b>Neutral</b></td><td>An accepted MAIN particle (SKELANA selection flag 0) with no track, charge 0 and a valid momentum</td></tr>
<tr><td><b>Selected photon</b></td><td>A neutral passing the DELPHI 98-160 photon definition, including merged <LaTeX formula="\pi^0" /> and conversions</td></tr>
<tr><td><b>Failed (HPC) candidate</b></td><td>A neutral with a photon record that fails that definition</td></tr>
<tr><td><b>No-record neutral</b></td><td>A neutral without a photon record: HCAL, FEMC or STIC cluster, or no linked shower</td></tr>
<tr><td><b>Non-photon neutral</b></td><td>Any neutral that is not a selected photon (failed candidates plus no-record neutrals)</td></tr>
<tr><td><b>Lead</b></td><td>The leading charged track of a thrust hemisphere</td></tr>
<tr><td><b>Near angle</b></td><td>Smallest angle from a neutral to any charged track</td></tr>
<tr><td><b>Part 0, 1, 2, 3+</b></td><td>Number of selected photons in a thrust hemisphere, at any distance from the lead</td></tr>
<tr><td><b>N0 to N7</b></td><td>Neutral selections of the variant tests (defined in the variants section)</td></tr>
<tr><td><b>A, B<LaTeX formula="\theta" />, C<LaTeX formula="\theta" />, _F</b></td><td>Options of the cone scan: drop all no-record neutrals; keep them within <LaTeX formula="\theta" /> of the lead; keep them so only in part 0; _F also drops failed candidates</td></tr>
</tbody>
</table>

<div class="st-source">Source: OBJECT_DEFINITION_PROPOSAL.md "Words used below"; tau_analysis/analysis/physics.py:291-296; rho_analyse.py header.</div>
