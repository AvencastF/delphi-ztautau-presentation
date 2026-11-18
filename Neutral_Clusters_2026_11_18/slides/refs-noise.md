---
class: st pres
---

# DELPHI documented HCAL noise and tagged it at analysis level; no source says DELSIM simulates it

<div class="st-sub">Reference survey, 17 November · DELPHI 99-157 LEDI 12, Table 9: 1999B random triggers (LEP2) · SKELANA 2.0, DELPHI 99-175 PROG 239</div>

<div class="st-cols st-cols-2">
<div>
<table class="num first-nw">
<thead><tr><th>HCAL noise shower, threshold</th><th>Probability per event</th></tr></thead>
<tbody>
<tr><td>0.1 GeV</td><td><LaTeX formula="5.15\pm0.18" /> %</td></tr>
<tr><td>0.5 GeV</td><td><LaTeX formula="2.21\pm0.12" /> %</td></tr>
<tr><td>2.5 GeV</td><td><LaTeX formula="0.25\pm0.04" /> %</td></tr>
<tr><td>5 GeV</td><td><LaTeX formula="0.10\pm0.03" /> %</td></tr>
</tbody>
</table>
<div class="st-cap">The note recommends <LaTeX formula="E>2.5" /> GeV, which reduces the noise probability from 5 % to 0.3 %. Noisy areas give showers up to 10–15 GeV. The HCAL is "noisier than the electromagnetic calorimeters". [S]</div>
</div>
<div>
<div class="co ok"><b>SKELANA [S]</b>Recommended tuning IFLCUT = 3: HCAL minimum energy 0. A noise routine (IHADRJ = 2) examines single-layer showers by energy, hits and depth.</div>
<div class="co ok"><b>Already applied [I]</b>Our converter runs IFLCUT = 3, IHADRJ = 2 (code). Tagged neutrals fail our selection flag, so the excess survives the tag.</div>
<div class="co open"><b>Gaps [U]</b>No LEP1 noise figure found. Nothing found states that DELSIM simulates HCAL noise. Tags tuned on LEP2; LEP1 performance undocumented.</div>
</div>
</div>

<div class="st-source">Source: NEUTRAL_CLUSTER_REFERENCES.md Sections 1.2, 1.3 and 3; DELPHI 99-157 Table 9; DELPHI 99-175 Sect. 9.2-9.3, App. B.</div>
