---
class: st pres
---

# Event level: dropping no-record neutrals shifts the visible mass by 0.4 GeV and costs <LaTeX formula="K^0_L" /> decays 8 GeV

<div class="st-sub"><span class="tag sim">sim</span> 40,000 generated <LaTeX formula="Z\to\tau\tau" /> (5,000 per energy point) · response = reconstructed minus generator visible mass · half-width = half the 16–84 % interval</div>

<table class="num first-nw">
<thead><tr><th rowspan="2">True content</th><th rowspan="2">Events</th><th colspan="4">Median response [GeV]</th><th colspan="4">Half-width [GeV]</th></tr>
<tr><th>N0</th><th>N2</th><th>N4</th><th>N5</th><th>N0</th><th>N2</th><th>N4</th><th>N5</th></tr></thead>
<tbody>
<tr><td>All</td><td>40,000</td><td><LaTeX formula="-0.57" /></td><td><LaTeX formula="-0.59" /></td><td><LaTeX formula="-0.99" /></td><td><LaTeX formula="-1.14" /></td><td>4.02</td><td>3.99</td><td>4.10</td><td>4.21</td></tr>
<tr><td>No <LaTeX formula="\pi^0" />, no <LaTeX formula="K^0_L" /></td><td>12,476</td><td><LaTeX formula="-0.02" /></td><td><LaTeX formula="-0.03" /></td><td><LaTeX formula="-0.10" /></td><td><LaTeX formula="-0.12" /></td><td>1.80</td><td>1.74</td><td>1.37</td><td>1.29</td></tr>
<tr><td><LaTeX formula="\ge2\,\pi^0" /></td><td>12,924</td><td><LaTeX formula="-2.48" /></td><td><LaTeX formula="-2.51" /></td><td><LaTeX formula="-3.30" /></td><td><LaTeX formula="-3.65" /></td><td>6.10</td><td>6.10</td><td>6.65</td><td>6.79</td></tr>
<tr class="hl"><td><LaTeX formula="K^0_L" /> in a <LaTeX formula="\tau" /> decay</td><td>842</td><td><LaTeX formula="-5.44" /></td><td><LaTeX formula="-5.49" /></td><td><LaTeX formula="-13.80" /></td><td><LaTeX formula="-14.75" /></td><td>9.25</td><td>9.28</td><td>11.57</td><td>11.84</td></tr>
</tbody>
</table>

<table class="sm num first-nw" style="margin-top:10px">
<thead><tr><th>Fraction below <LaTeX formula="-10" /> GeV</th><th>N0</th><th>N2</th><th>N4</th><th>N5</th></tr></thead>
<tbody>
<tr><td>All</td><td>0.092</td><td>0.093</td><td>0.120</td><td>0.125</td></tr>
<tr><td><LaTeX formula="K^0_L" /> in a <LaTeX formula="\tau" /> decay</td><td>0.317</td><td>0.317</td><td>0.640</td><td>0.664</td></tr>
</tbody>
</table>

<div class="co warn" style="margin-top:8px"><b>Cost</b><LaTeX formula="K^0_L" /> energy is deposited in the HCAL and is dropped by N4 and N5. N2 leaves all groups unchanged.</div>

<div class="st-source">Source: visible_mass_20261117/variants/out/V3_response.csv (var mvis; columns median_bias, core_halfwidth, frac_lt_m10); generator subset from variants/logs/gen.log.</div>
