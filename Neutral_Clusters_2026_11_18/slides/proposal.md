---
class: st pres
---

# Proposed object list: keep tracks and selected photons, flag failed candidates, drop no-record neutrals

<div class="st-sub"><span class="tag decision">proposal</span> draft of 18 November, updated with the cone scan · not adopted, not implemented, not validated</div>

<table>
<thead><tr><th>Object</th><th>Proposed treatment</th><th>Reason</th></tr></thead>
<tbody>
<tr><td>Charged tracks</td><td>keep, selection unchanged</td><td>tracks and angles agree</td></tr>
<tr><td>Selected photons (incl. merged <LaTeX formula="\pi^0" />, conversions)</td><td>keep, unchanged</td><td>data/MC 1.029 per event</td></tr>
<tr class="hl"><td>Failed HPC candidates</td><td>keep, with a stored status flag; dropping them (N5) becomes a systematic variation</td><td>75 / 55 / 37 % of their energy is real <LaTeX formula="\pi^0" /> energy in parts 0 / 1 / 2; rate data/MC 1.40</td></tr>
<tr class="hl"><td>No-record neutrals</td><td>drop, under option A, B or C; after the cone scan B20 was the candidate; the owner chose C20 (slide 77); both options in 8eb8db5</td><td>far ones are unsimulated noise; mass <LaTeX formula="\chi^2" /> 70.7 to 31.1 (N4), 43.7 (B20 full run)</td></tr>
<tr><td>Every event and hemisphere variable</td><td>re-derive from the new list, including preselection cuts and ML inputs</td><td>one list everywhere</td></tr>
<tr><td>Today's definition</td><td>keep as a configurable variant</td><td>systematics</td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:10px"><b>Left as they are</b><LaTeX formula="E_{\rm rad}" /> and the branching-paper visible energy (raw EM showers; a separate decision), and the classic <LaTeX formula="\rho" /> and <LaTeX formula="\pi" /> identification (selected photons only, not affected).</div>

<div class="st-source">Source: OBJECT_DEFINITION_PROPOSAL.md Sections 1, 4 and 5; failed-candidate rate 0.202 vs 0.144 from origin/out/T1_rate_status_origin.csv.</div>
