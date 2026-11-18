---
class: st pres dense
---

# <LaTeX formula="\rho" /> <LaTeX formula="\pi^0" /> pass, old against new files: categories, truth response and <LaTeX formula="\rho" /> observables unchanged; only the hemisphere visible mass moves

<div class="st-sub"><span class="tag sim">sim</span> <span class="tag data">data</span> job 61523238 · owner's pass code used read-only · substitute leg table: classic <LaTeX formula="\pi" /> and <LaTeX formula="\rho" /> legs, analytic taus, not the model-C legs of the joint fit</div>

<div class="st-cols st-cols-2">
<table class="sm num first-nw">
<thead><tr><th>True <LaTeX formula="\rho" /> (MC)</th><th>Old</th><th>New</th></tr></thead>
<tbody>
<tr><td>Category pair / merged</td><td>0.2255 / 0.1131</td><td>0.2255 / 0.1132</td></tr>
<tr><td>Category single / fallback</td><td>0.5425 / 0.1189</td><td>0.5424 / 0.1190</td></tr>
<tr><td>Migration of matched legs</td><td colspan="2">none; 5,966 legs only in old (membership)</td></tr>
<tr><td><LaTeX formula="\Delta m(\pi\pi^0)" /> median [GeV]</td><td><LaTeX formula="-0.0258" /></td><td><LaTeX formula="-0.0258" /></td></tr>
<tr><td><LaTeX formula="\Delta m" /> half-width [GeV]</td><td>0.0766</td><td>0.0766</td></tr>
<tr><td><LaTeX formula="E_{\pi^0}" /> ratio median</td><td>0.9156</td><td>0.9157</td></tr>
</tbody>
</table>
<table class="sm num first-nw">
<thead><tr><th>Data/MC shape <LaTeX formula="\chi^2" /></th><th>ndf</th><th>Old</th><th>New</th></tr></thead>
<tbody>
<tr><td><LaTeX formula="m(\pi\pi^0)" /></td><td>25</td><td>218.5</td><td>218.1</td></tr>
<tr><td><LaTeX formula="\cos\theta^*" /></td><td>19</td><td>29.1</td><td>29.1</td></tr>
<tr><td><LaTeX formula="x_\rho" /></td><td>20</td><td>22.8</td><td>22.8</td></tr>
<tr><td><LaTeX formula="E_{\pi^0}" /></td><td>39</td><td>112.6</td><td>112.7</td></tr>
<tr class="hl"><td>Hemisphere visible mass</td><td>25</td><td>520.6</td><td>151.4</td></tr>
</tbody>
</table>
</div>

<div class="co ok" style="margin-top:6px"><b>Hemisphere visible mass</b>520.6 old; 219.4 with non-objects removed (emulated); 149.3 with C20 added (emulated); 151.4 new files. Most of the gain comes from removing the SKELANA-rejected particles; the emulation agrees with the run.</div>

<div class="st-source">Source: rho_pass/compare/R0_yields_categories.csv (mc_truth_rho), R1_category_migration.csv, R3_truth_response.csv (row all), R4_datamc_chi2.csv (category all, chi2_shape; passes old, obj_n0, obj_c20, new).</div>
