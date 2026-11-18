---
class: st pres
---

# <LaTeX formula="\rho" /> hemisphere mass under N4: part 0 loses 0.25 GeV, parts 1 and 2 shift by 0.03 GeV and get twice as sharp

<div class="st-sub"><span class="tag sim">sim</span> true <LaTeX formula="\rho" /> hemispheres of 80,000 generated <LaTeX formula="Z\to\tau\tau" /> (10,000 per energy point) · response = reconstructed minus generator hemisphere visible mass · tails: response below <LaTeX formula="-0.2" /> or above <LaTeX formula="+0.2" /> GeV</div>

<table class="num first-nw">
<thead><tr><th rowspan="2">Part</th><th rowspan="2">Hemis.</th><th colspan="2">Median [GeV]</th><th colspan="2">Half-width [GeV]</th><th colspan="2">Low tail</th><th colspan="2">High tail</th><th>N1 shift</th></tr>
<tr><th>N0</th><th>N4</th><th>N0</th><th>N4</th><th>N0</th><th>N4</th><th>N0</th><th>N4</th><th>[GeV]</th></tr></thead>
<tbody>
<tr class="hl"><td>0</td><td>5,806</td><td><LaTeX formula="-0.33" /></td><td><LaTeX formula="-0.58" /></td><td>0.44</td><td>0.29</td><td>0.60</td><td>0.81</td><td>0.17</td><td>0.07</td><td><LaTeX formula="-0.08" /></td></tr>
<tr><td>1</td><td>26,858</td><td><LaTeX formula="-0.04" /></td><td><LaTeX formula="-0.07" /></td><td>0.25</td><td>0.12</td><td>0.14</td><td>0.19</td><td>0.19</td><td>0.05</td><td><LaTeX formula="-0.01" /></td></tr>
<tr><td>2</td><td>12,599</td><td>0.04</td><td>0.00</td><td>0.51</td><td>0.21</td><td>0.04</td><td>0.05</td><td>0.34</td><td>0.20</td><td><LaTeX formula="-0.02" /></td></tr>
<tr><td>3+</td><td>3,011</td><td>0.56</td><td>0.37</td><td>1.51</td><td>1.01</td><td>0.01</td><td>0.02</td><td>0.72</td><td>0.64</td><td><LaTeX formula="-0.13" /></td></tr>
<tr><td>All</td><td>48,274</td><td><LaTeX formula="-0.02" /></td><td><LaTeX formula="-0.05" /></td><td>0.40</td><td>0.20</td><td>0.16</td><td>0.21</td><td>0.26</td><td>0.13</td><td><LaTeX formula="-0.01" /></td></tr>
</tbody>
</table>

<div class="st-cols st-cols-2" style="margin-top:10px">
<div class="co open"><b>Degrades</b>Part 0 (11.6 % of <LaTeX formula="\rho" />): median <LaTeX formula="-0.25" /> GeV, low tail <LaTeX formula="+0.21" />. Part 3+: <LaTeX formula="-0.19" /> GeV.</div>
<div class="co ok"><b>Improves</b>Parts 1 and 2 (82 %): half-width 0.25 to 0.12 and 0.51 to 0.21 GeV; high tail down by 0.14.</div>
</div>

<div class="st-source">Source: visible_mass_20261117/variants/out_rho/R2_response.csv (mode rho) and R5_summary.csv (shifts and tail changes vs N0); NMAX_GEN 10000 in run_rho_job.sh.</div>
