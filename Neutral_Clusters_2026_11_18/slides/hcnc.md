---
class: st pres
---

# HCNC and xsDST_HCAL energies match one-to-one in some years and not in others; not interpreted

<div class="st-sub"><span class="tag data">data</span> <span class="tag sim">sim</span> muon-pair events · two HCAL collections in the converter output compared per event · observation only</div>

<table class="num first-nw">
<thead><tr><th>Year</th><th>Sample</th><th>Events</th><th>Equal cluster counts</th><th>Linked energies equal within 1 MeV</th></tr></thead>
<tbody>
<tr><td>1992</td><td>data</td><td>14,711</td><td>99.7 %</td><td>99.97 %</td></tr>
<tr><td>1992</td><td>MC</td><td>134,202</td><td>99.8 %</td><td>0.01 %</td></tr>
<tr><td>1993</td><td>data</td><td>14,184</td><td>99.7 %</td><td>99.98 %</td></tr>
<tr><td>1993</td><td>MC</td><td>134,429</td><td>99.8 %</td><td>0.26 %</td></tr>
<tr class="hl"><td>1994</td><td>data</td><td>28,688</td><td>99.7 %</td><td>0.13 %</td></tr>
<tr><td>1994</td><td>MC</td><td>265,452</td><td>99.7 %</td><td>0.26 %</td></tr>
<tr><td>1995</td><td>data</td><td>13,148</td><td>99.7 %</td><td>99.98 %</td></tr>
<tr><td>1995</td><td>MC</td><td>116,182</td><td>99.8 %</td><td>100.00 %</td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:10px"><b>Reading</b>The match follows the processing version, not data against MC. HCNC is re-associated by HACCOR; why the energies differ was not studied.</div>

<div class="st-source">Source: visible_mass_20261117/noise/out/M8_hcnc_vs_hcal.csv (frac_equal_counts, frac_linked_energy_equal_1MeV); guide entry of 17 November (muon-pair noise).</div>
