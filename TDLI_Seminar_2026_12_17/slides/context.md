---
layout: model
---

# Comparison with other collider results

::stage::

<div class="tight">

| System | Experiment | <LaTeX formula="\sqrt s" /> | Spin state | Entanglement | Steering | Bell inequality |
|---|---|---|---|:-:|:-:|:-:|
| <LaTeX formula="t\bar t" /> | ATLAS, CMS <small>Nature 633 (2024) 542</small><small>RPP 87 (2024) 117801</small> | 13 TeV | one observable, <LaTeX formula="D" /> <small>at the production threshold</small> | <LaTeX formula="> 5\sigma" /> | <span class="no">–</span> | <span class="no">–</span> |
| <LaTeX formula="t\bar t" /> | CMS <small>PRD 110 (2024) 112016</small> | 13 TeV | measured matrix, differential <small>all coefficients, in bins</small> | <LaTeX formula="6.7\sigma" /><small>high <LaTeX formula="m_{t\bar t}" /></small> | <span class="no">–</span> | <span class="no">–</span> |
| <LaTeX formula="H\to ZZ^*" /> | ATLAS <small>PRL 137 (2026) 111804</small> | 13–13.6 TeV | hypothesis test <small>full angular distribution; SM decays assumed</small> | <LaTeX formula="4.7\sigma" /> | <span class="no">–</span> | <span class="no">–</span> |
| <LaTeX formula="\Lambda\bar\Lambda" /> | BESIII <small>Nat. Commun. 16 (2025) 4948</small> | 3.1 GeV <small><LaTeX formula="J/\psi" /> mass</small> | assumed: singlet from <LaTeX formula="\eta_c\to\Lambda\bar\Lambda" /> <small>inequality tested on the <LaTeX formula="p\bar p" /> angle</small> | <span class="no">–</span> | <span class="no">–</span> | <LaTeX formula="> 5.2\sigma" /> |
| <LaTeX formula="\Lambda\bar\Lambda" /> | BESIII <small>Sci. Bull. 71 (2026) 4404</small> | 3.7 GeV <small><LaTeX formula="\psi(3686)" /> mass</small> | matrix from two fitted parameters <small>production model, <LaTeX formula="\alpha_\psi" /> and <LaTeX formula="\Delta\Phi" /></small> | <span class="no">–</span> | <span class="no">–</span> | <LaTeX formula="3.7\sigma" /> |
| <LaTeX formula="\tau^+\tau^-" /> | <span class="win">this work</span> | 91 GeV <small><LaTeX formula="Z" /> pole</small> | <span class="win">measured matrix, unconstrained</span> <small>15 coefficients free</small> | <span class="win"><LaTeX formula="\gg5\sigma" /></span> | <span class="win"><LaTeX formula="8.3\sigma" /></span> | <span class="win"><LaTeX formula="5.2\sigma" /></span> |

</div>

<div class="rsrc leg">– : no significance quoted</div>

<div class="g3">
<div class="rp card"><b>First in a lepton pair</b><p>entangled, steerable, <strong>Bell-nonlocal</strong></p></div>
<div class="rp card"><b>State measured, not assumed</b><p><strong>15 coefficients free</strong>, incl. polarisation</p></div>
<div class="rp card"><b>Single fit</b><p>all quantities from <strong>one matrix</strong></p></div>
</div>

<!--
Where does this stand among other collider results? This table is not complete, but it has the measurements closest to ours.

For top quarks at the LHC, ATLAS and CMS observed entanglement in 2024 using one marker, a single combination of the correlation matrix, close to the production threshold. CMS has also measured all fifteen coefficients in bins and finds entanglement at high mass at 6.7 sigma. The top-quark state at the LHC is not expected to show a Bell violation with present data.

For Higgs decays to Z pairs, ATLAS reported strong evidence of entanglement this year, at 4.7 sigma. That is a system of two spin-one particles.

BESIII has two results with Lambda hyperon pairs, taken at two different resonances. The first uses J/psi data: the Lambda pair comes from the decay of the eta-c, which has spin zero, so the pair is in the spin-singlet state by construction. They test an inequality directly on the angle between the proton and the antiproton, with space-like separated decays, and report a violation above 5.2 sigma. No spin density matrix is measured there. The second uses psi(3686) data: the pair comes from a spin-one state, the matrix is fixed by two fitted production parameters, and the CHSH violation computed from it is 3.7 sigma. The difference from our measurement is that we do not assume the state: the fifteen coefficients are free, and entanglement, steering and Bell nonlocality are read from the measured matrix.

What is new in our measurement? It is the first for a pair of leptons. All fifteen coefficients are left free, in a state that has a parity-violating polarisation together with the entanglement. And from that one measured matrix we establish all three levels of the hierarchy: entanglement, steering and Bell nonlocality.
-->

<style>
.tight td, .tight th { white-space:nowrap; } .tight th { font-size:11.5px !important; } .tight td { font-size:14.5px !important; padding-top:12px !important; padding-bottom:12px !important; }
.g3 { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:14px; margin-top:12px; }
.leg { text-align:right; color:var(--model-muted); margin-top:4px; } .tight .no { color:var(--model-muted); } .g3 .rp { margin:0; }
.rsrc { font-size:9.6px; }
.tight td small { display:block !important; margin:0 !important; font-size:10.5px !important; line-height:1.25; color:var(--model-muted); }
.tight td { padding-top:7px !important; padding-bottom:7px !important; }
</style>
