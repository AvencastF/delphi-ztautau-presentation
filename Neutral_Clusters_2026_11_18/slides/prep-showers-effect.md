---
class: st pres
---

# S1 changes few events: 0.7 % for <LaTeX formula="E_{\rm rad}" />, 3.7 % for the branching-paper visible energy; data/MC moves by a few units

<div class="st-sub"><span class="tag data">data</span> <span class="tag sim">sim</span> job 61520834 · C20 applied, preselection re-applied · events that would newly pass the <LaTeX formula="E_{\rm rad}" /> cut under S1 are not in the skim and not counted</div>

<div class="st-cols st-cols-21">
<div class="st-fig" style="height:300px"><ZoomablePlot src="/figures/prep_events_changed.png" alt="fraction of events whose shower sum changes under S1, data and Z to tau tau MC" /></div>
<div>
<table class="sm num first-nw">
<thead><tr><th>Data/MC rate <LaTeX formula="\chi^2" /></th><th>ndf</th><th>S0</th><th>S1</th></tr></thead>
<tbody>
<tr><td><LaTeX formula="E_{\rm rad}/E_{\rm beam}" /></td><td>40</td><td>72.0</td><td>69.5</td></tr>
<tr><td>Cone sum, hemisphere 0</td><td>40</td><td>66.8</td><td>67.4</td></tr>
<tr><td>Cone sum, hemisphere 1</td><td>40</td><td>50.2</td><td>49.6</td></tr>
<tr class="hl"><td>Branching-paper <LaTeX formula="E_{\rm vis}" /></td><td>23</td><td>52.8</td><td>46.8</td></tr>
</tbody>
</table>
<div class="st-cap">Mean change where changed, data | <LaTeX formula="Z\to\tau\tau" />: <LaTeX formula="E_{\rm rad}/E_{\rm beam}" /> <LaTeX formula="-0.063" /> | <LaTeX formula="-0.055" />; branching-paper <LaTeX formula="E_{\rm vis}" /> <LaTeX formula="-2.54" /> | <LaTeX formula="-2.50" /> GeV. <LaTeX formula="E_{\rm rad}" /> changes in 4.8 % of Bhabha and 1.4 % of <LaTeX formula="Z\to\mu\mu" /> events.</div>
</div>
</div>

<div class="co decision" style="margin-top:6px"><b>Owner decision</b>S0: shower sums stay unchanged, a detector-level layer separate from the object list. Every classic, strict and exclusive ID decision is identical under S0 and S1 by construction.</div>

<div class="st-source">Source: variants/out_showersums/H2_change_per_variable.csv (frac_changed, mean_change_if_changed; figure redrawn) and H2_datamc_chi2.csv (chi2, ndf).</div>
