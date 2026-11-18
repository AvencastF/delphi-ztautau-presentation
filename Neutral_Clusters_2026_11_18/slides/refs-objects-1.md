---
class: st pres dense
---

# Object treatment in DELPHI, part 1: photons, association and HCAL neutrals

<div class="st-sub">Reference survey, 17 November · values as stated in the sources; [S] stated, [I] inference, [U] not found</div>

<table class="sm">
<thead><tr><th>Object</th><th>Treatment</th><th>Cut values</th><th>Source</th></tr></thead>
<tbody>
<tr><td>HPC photon, reconstruction</td><td>0.5 deg grid with local-maximum splitting; showers linked to extrapolated tracks; neutral if not associated</td><td>not stated</td><td>NIM A378 Sect. 11.1, 13 [S]</td></tr>
<tr><td>HPC photon, <LaTeX formula="\tau" /> polarisation</td><td>five-class pattern recognition; shape rejects hadronic showers</td><td><LaTeX formula="E>0.5" /> GeV; shape cuts not quantified</td><td>EPJ C14 Sect. 4.3 [S]</td></tr>
<tr><td>HPC photon, hadronic BR</td><td>longitudinal and transverse profile cuts</td><td><LaTeX formula="E_{\rm sh}>0.5" /> GeV; <LaTeX formula="d^2 E_{\rm sh}>10\ \mathrm{deg^2\,GeV}" /></td><td>hep-ex/0603044 Sect. 4.2.3 [S]</td></tr>
<tr><td>Fake photons, hadronic BR</td><td>fake rate MC vs data from the small <LaTeX formula="d^2E" /> region</td><td>agreement 3 % relative; photon splitting data/MC <LaTeX formula="1.15\pm0.02" />, MC reweighted</td><td>hep-ex/0603044 Sect. 4.2.1, 4.2.3 [S]</td></tr>
<tr><td>Merged <LaTeX formula="\pi^0" /></td><td>HPC substructure, neural network</td><td>clusters <LaTeX formula=">5" /> GeV (BR), <LaTeX formula=">6" /> GeV (NIM, EPJ C14)</td><td>hep-ex/0603044 4.2.1; NIM 13.2 [S]</td></tr>
<tr><td>Track–shower association</td><td>tracks extrapolated by descending momentum; remaining hits seed neutrals</td><td>HPC 2 deg, FEMC 5 deg, HCAL 6 deg; new neutral if <LaTeX formula="E_{\rm ass}-p>2.5\sigma" /></td><td>NIM A378 Sect. 15 [S]</td></tr>
<tr><td>Neutral HCAL cluster</td><td>HCNC after HACFIX, re-associated by HACCOR; SKELANA: no energy cut, noise tag IHADRJ</td><td>EHAC = 0 GeV; IHADRJ = 2 (single-layer showers; cuts not stated)</td><td>DELPHI 97-146/147/148; 99-175 Sect. 9.2-9.3, App. B [S]</td></tr>
<tr class="hl"><td>Neutral HCAL in <LaTeX formula="\tau" /> selection</td><td>not used in visible energy, <LaTeX formula="E_{\rm rad}" /> or classification</td><td>none</td><td>NIM 17.2.3; NPB 418; EPJ C10 4.1; EPJ C14 4.4-6; hep-ex/0603044 4.1 [S]</td></tr>
</tbody>
</table>

<div class="st-source">Source: NEUTRAL_CLUSTER_REFERENCES.md Section 2 table (rows 1–9).</div>
