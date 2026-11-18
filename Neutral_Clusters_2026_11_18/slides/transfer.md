---
class: st pres
---

# Transfer test: muon-pair noise predicts the tau excess beyond 45 deg, but only a third of it at 20–45 deg

<div class="st-sub"><span class="tag data">data</span> prediction = muon-pair density per steradian times the tau events' exposure, summed over years, data and MC · corrected numbers of 18 November</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:285px"><ZoomablePlot src="/figures/transfer.png" alt="tau excess of non-photon neutrals, observed versus predicted from muon pairs, per detector and angular band" /></div>
<table class="sm num first-nw">
<thead><tr><th>Band from both leads</th><th>Obs. data</th><th>Obs. MC</th><th>Obs. excess</th><th>Pred. excess</th></tr></thead>
<tbody>
<tr class="hl"><td>HCAL, <LaTeX formula="\ge45" /> deg</td><td>2548</td><td>445.4</td><td><LaTeX formula="2103\pm50" /></td><td>2234</td></tr>
<tr class="hl"><td>HCAL, 20–45 deg</td><td>4221</td><td>2330.1</td><td><LaTeX formula="1891\pm65" /></td><td>604</td></tr>
<tr><td>FEMC, <LaTeX formula="\ge45" /> deg</td><td>1818</td><td>1104.6</td><td><LaTeX formula="713\pm43" /></td><td>826</td></tr>
<tr><td>no shower, <LaTeX formula="\ge45" /> deg</td><td>1799</td><td>1292.6</td><td><LaTeX formula="506\pm42" /></td><td>511</td></tr>
</tbody>
</table>
</div>

<div class="st-cols st-cols-2" style="margin-top:8px">
<div class="co ok"><b>Beyond 45 deg</b>The excess is unsimulated noise-like activity, also present in muon pairs.</div>
<div class="co warn"><b>20–45 deg</b>About one third is noise (604 of 1891). The rest is attributed to hadron-shower spread around the tau decay products (not tested); the tau MC itself has 2330 there.</div>
</div>

<div class="st-source">Source: noise/out/M6_transfer.csv, rows year = all. Excess = data minus MC (derived); error = square root of the data count (derived; other errors not in the table).</div>

<!--
Correction (guide, 2026-11-18): the first version of the guide entry gave every figure twice too large because per-year rows were summed together with the year = all row. Ratios and conclusions unchanged. Values used here are the year = all rows only.
HCAL >=20 deg: observed excess 6769 - 2775.6 = 3993; predicted 2898.3 - 69.1 = 2829 (derived, not shown).
-->
