---
class: st pres
---

# By detector origin, HCAL clusters carry the largest excess, 94 per 1000 events

<div class="st-sub"><span class="tag data">data</span> origin job 61493908 · calibrated run, full statistics · non-photon neutrals per event by linked shower · statistical errors</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:345px"><ZoomablePlot src="/figures/origin_rates.png" alt="non-photon neutrals per event by detector origin, data and MC, with ratio" /></div>
<table class="sm num first-nw">
<thead><tr><th>Origin</th><th>Data</th><th>MC</th><th>Data / MC</th><th>Excess / 1000</th><th>Shape <LaTeX formula="\chi^2" /></th></tr></thead>
<tbody>
<tr class="hl"><td>HCAL</td><td>0.451</td><td>0.357</td><td><LaTeX formula="1.263\pm0.008" /></td><td>+94</td><td>787 / 24</td></tr>
<tr><td>HPC</td><td>0.237</td><td>0.183</td><td><LaTeX formula="1.292\pm0.011" /></td><td>+53</td><td>1085 / 24</td></tr>
<tr><td>FEMC</td><td>0.063</td><td>0.046</td><td><LaTeX formula="1.360\pm0.023" /></td><td>+17</td><td>171 / 18</td></tr>
<tr><td>no shower</td><td>0.062</td><td>0.051</td><td><LaTeX formula="1.207\pm0.020" /></td><td>+11</td><td>74 / 24</td></tr>
<tr><td>STIC</td><td>0.017</td><td>0.014</td><td><LaTeX formula="1.173\pm0.038" /></td><td>+2</td><td>205 / 19</td></tr>
<tr><td colspan="6" style="color:var(--fg-1)">by status</td></tr>
<tr><td>HPC failed cand.</td><td>0.202</td><td>0.144</td><td><LaTeX formula="1.397\pm0.013" /></td><td>+57</td><td></td></tr>
<tr><td>HPC selected photons</td><td>1.294</td><td>1.251</td><td><LaTeX formula="1.034\pm0.004" /></td><td>+43</td><td></td></tr>
</tbody>
</table>
</div>

<div class="st-cap">The energy spectra differ too (shape <LaTeX formula="\chi^2" /> column): not a pure rate difference. Closure of the job: the rebuilt mass equals the stored visible mass to <LaTeX formula="1.6\times10^{-10}" />; no unmatched and no recovered neutrals.</div>

<div class="st-source">Source: visible_mass_20261117/origin/out/T1_rate_nongam_origin.csv (figure, redrawn; data error derived as rate divided by the square root of the count) T1_rate_status_origin.csv and T3_scale_vs_rate.csv (shape_chi2, shape_ndf); closure from the guide entry of 17 November.</div>
