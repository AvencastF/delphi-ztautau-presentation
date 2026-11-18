---
class: st pres
---

# Rebuilding the mass without non-photon neutrals brings <LaTeX formula="\chi^2" /> from 72.4 to 24.4 per 23 bins

<div class="st-sub"><span class="tag data">data</span> calibrated run · mass rebuilt identically in data and MC · <LaTeX formula="Z\to\tau\tau" /> MC 13 % subset (nominal here 72.4, full statistics 70.7) · statistical errors</div>

<table class="num first-nw">
<thead><tr><th>Neutrals in the mass</th><th>Rate <LaTeX formula="\chi^2" /> / 23</th><th>Shape <LaTeX formula="\chi^2" /> / 22</th><th>60–75 GeV</th><th>75–96 GeV</th></tr></thead>
<tbody>
<tr><td>All (nominal)</td><td>72.4</td><td>68.4</td><td><LaTeX formula="1.062\pm0.014" /></td><td><LaTeX formula="1.157\pm0.027" /></td></tr>
<tr><td>Without failed HPC candidates</td><td>49.0</td><td>44.6</td><td><LaTeX formula="1.054\pm0.014" /></td><td><LaTeX formula="1.134\pm0.027" /></td></tr>
<tr><td>Without no-record neutrals</td><td>32.3</td><td>26.0</td><td><LaTeX formula="1.028\pm0.015" /></td><td><LaTeX formula="1.087\pm0.031" /></td></tr>
<tr class="hl"><td>Without both (selected photons only)</td><td>24.4</td><td>18.0</td><td><LaTeX formula="1.017\pm0.015" /></td><td><LaTeX formula="1.061\pm0.031" /></td></tr>
<tr><td>Without any neutral more than 20 deg from its hemisphere track</td><td>54.5</td><td>49.2</td><td><LaTeX formula="1.057\pm0.014" /></td><td><LaTeX formula="1.118\pm0.027" /></td></tr>
<tr><td>Without non-photon neutrals below 2 GeV</td><td>48.9</td><td>44.0</td><td><LaTeX formula="1.052\pm0.014" /></td><td><LaTeX formula="1.137\pm0.027" /></td></tr>
</tbody>
</table>

<div class="co ok" style="margin-top:12px"><b>Localised</b>The excess sits in non-photon neutrals; tracks plus selected photons describe the mass.</div>
<div class="co warn"><b>Not yet known</b>Which detector produces them, and whether their rate or their energy is wrong. Next slides.</div>

<div class="st-source">Source: visible_mass_20261117/out/H_variants_calib.csv (rows m_all, m_no_fail, m_no_norec, m_no_nongam, m_no_far, m_no_soft).</div>

<!--
m_no_far = no neutral of any status more than 20 deg from the charged track of its hemisphere; m_no_soft = no non-photon neutral below 2 GeV (visible_mass_20261117/variants.py header lines 8-10, the first-study variants script). Range ratios r 60-75 and r 75-96 with e columns, three decimals.
-->
