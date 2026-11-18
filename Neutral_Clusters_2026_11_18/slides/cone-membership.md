---
class: st pres
---

# Re-applying the preselection removes 0.35 % of data events under B20, 0.49 % under C20 and 0.90 % under A

<div class="st-sub"><span class="tag data">data</span> job 61500458 · events of today's selection that fail <LaTeX formula="E_{\rm vis}>8" /> GeV or <LaTeX formula="p_T>0.4" /> GeV after the neutrals are dropped · MC weighted</div>

<table class="num first-nw">
<thead><tr><th>Selection</th><th>Data leaving</th><th>Data fraction</th><th>MC fraction</th><th>By <LaTeX formula="E_{\rm vis}" /></th><th>By <LaTeX formula="p_T" /> only</th></tr></thead>
<tbody>
<tr><td>A</td><td>561</td><td>0.90 %</td><td>0.88 %</td><td>364</td><td>197</td></tr>
<tr><td>B10</td><td>377</td><td>0.61 %</td><td>0.56 %</td><td>269</td><td>108</td></tr>
<tr class="hl"><td>B20</td><td>216</td><td>0.35 %</td><td>0.27 %</td><td>151</td><td>65</td></tr>
<tr><td>B30</td><td>185</td><td>0.30 %</td><td>0.25 %</td><td>137</td><td>48</td></tr>
<tr class="hl"><td>C20</td><td>302</td><td>0.49 %</td><td>0.41 %</td><td>166</td><td>136</td></tr>
<tr><td>B20_F</td><td>360</td><td>0.58 %</td><td>0.44 %</td><td>229</td><td>131</td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:10px"><b>One-sided</b>The stored events were selected with N0, so only events leaving are seen. Events whose <LaTeX formula="p_T" /> rises above 0.4 GeV when a neutral is dropped could enter; the scan estimates them as equal to those leaving by <LaTeX formula="p_T" /> (B20: 65 data events) but cannot count them.</div>

<div class="st-source">Source: variants/out_cone/S0_membership.csv (leaving, leaving_frac, leaving_by_evis, leaving_by_pt_only, entering_estimate_pt); cone_scan.py header.</div>
