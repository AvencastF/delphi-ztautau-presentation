---
class: st pres dense
---

# Object treatment in DELPHI, part 2: forward calorimeters, SKELANA thresholds and event cuts

<div class="st-sub">Reference survey, 17 November · values as stated in the sources; [S] stated, [U] not found</div>

<table class="sm">
<thead><tr><th>Object</th><th>Treatment</th><th>Cut values</th><th>Source</th></tr></thead>
<tbody>
<tr><td>FEMC neutral</td><td>lead glass; 3 by 3 clustering; <LaTeX formula="\chi^2" /> track match</td><td>EFEMC = 0.4 GeV; noise 35 MeV per channel; LEP2 noise 4.5 % above 0.5 GeV, 0.05 % above 2.5 GeV</td><td>NIM 11.2; 99-175 App. B; 99-157 Table 9 [S]</td></tr>
<tr><td>STIC neutral</td><td>luminometer; excluded from <LaTeX formula="\tau" /> visible energy below 12 deg</td><td>ESTIC = 0.3 GeV; reject single-tower neutrals above 2 GeV; off-momentum veto; reject showers below 3 deg</td><td>99-175 Sect. 9.2, 9.4; hep-ex/0603044 Sect. 5 [S]</td></tr>
<tr><td>HPC neutral, SKELANA</td><td>minimum energy</td><td>EHPC = 0.3 GeV; LEP2 HPC noise 0.05 % above 0.5 GeV</td><td>99-175 App. B; 99-157 Table 9 [S]</td></tr>
<tr><td>Recovered neutral</td><td>rejected track becomes a neutral if its calorimeter energy is large</td><td>RECCAL = 5 GeV</td><td>99-175 Sect. 10.3, App. B [S]</td></tr>
<tr><td>Visible energy (<LaTeX formula="\tau" />)</td><td>charged momenta plus neutral EM energy</td><td>8 GeV; <LaTeX formula="0.0875\,E_{\rm cm}" />; <LaTeX formula="0.09\sqrt{s}" />; <LaTeX formula="0.4\,p_{\rm beam}" /></td><td>see previous slides [S]</td></tr>
<tr><td><LaTeX formula="E_{\rm rad}" /></td><td><LaTeX formula="\sqrt{E_1^2+E_2^2}" /> of EM energy in 30 deg cones</td><td><LaTeX formula="<E_{\rm beam}" />; <LaTeX formula="<0.7\,p_{\rm beam}" /> (PLB 404)</td><td>EPJ C14 Sect. 5; NIM 17.2.3 [S]</td></tr>
<tr><td>DELPHI 98-160 photon note</td><td>not located; project rules used instead</td><td><LaTeX formula="E>0.5" /> GeV, <LaTeX formula="d^2E>10\ \mathrm{deg^2\,GeV}" />, 2–20 deg for 1-prongs</td><td>[U]; <span class="id">PHOTON_DEFINITION_20261104.md:13-21</span></td></tr>
</tbody>
</table>

<div class="st-source">Source: NEUTRAL_CLUSTER_REFERENCES.md Section 2 table (rows 10–16).</div>
