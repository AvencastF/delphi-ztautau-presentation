---
layout: model
clicks: 2
---

# What has been observed at colliders

::stage::

<div class="tight landscape">

| System | Experiment | Observed | Signif. | Reference |
|---|---|---|---|---|
| <LaTeX formula="t\bar t" /> quarks | ATLAS, CMS | entanglement, near threshold | <LaTeX formula="> 5\sigma,\ 5.1\sigma" /> | <a href="https://doi.org/10.1038/s41586-024-07824-z">Nature 633 (2024) 542</a> · <a href="https://doi.org/10.1088/1361-6633/ad7e4d">RPP 87 (2024) 117801</a> |
| <LaTeX formula="t\bar t" /> quarks | CMS | entanglement, from all 15 coefficients | <LaTeX formula="6.7\sigma" /> | <a href="https://doi.org/10.1103/PhysRevD.110.112016">PRD 110 (2024) 112016</a> |
| <LaTeX formula="H\to ZZ^*" /> bosons | ATLAS | entanglement of the <LaTeX formula="Z" /> pair, evidence | <LaTeX formula="4.7\sigma" /> | <a href="https://doi.org/10.1103/y1nh-1b82">PRL 137 (2026) 111804</a> |
| <LaTeX formula="\Lambda\bar\Lambda" /> hyperons | BESIII | a Bell-type inequality violated | <LaTeX formula="5.2\sigma" /> | <a href="https://doi.org/10.1038/s41467-025-59498-4">Nat. Commun. 16 (2025) 4948</a> |
| <LaTeX formula="\Lambda\bar\Lambda" /> hyperons | BESIII | CHSH violated, 2-parameter matrix | <LaTeX formula="3.7\sigma" /> | <a href="https://doi.org/10.1016/j.scib.2026.09.056">Sci. Bull. 71 (2026) 4404</a> |
| <LaTeX formula="B^0\bar B^0" /> mesons | Belle | flavour entanglement | <LaTeX formula="13\sigma" /> | <a href="https://doi.org/10.1103/PhysRevLett.99.131802">PRL 99 (2007) 131802</a> |
| <LaTeX formula="\tau^+\tau^-" /> leptons | <span class="win">this work</span> | <span class="win">the complete spin state</span> | | |

</div>

<div class="two">
<div v-click="1">
<h3>Never in a pair of leptons</h3>
<p>quarks, bosons, hadrons: all seen; leptons: a clean state, a precise prediction</p>
</div>
<div v-click="2">
<h3><LaTeX formula="\tau" /> pairs are feasible, if the neutrinos are inferred</h3>
<p>my LHC study, <a href="https://doi.org/10.1007/JHEP04(2026)190">JHEP 04 (2026) 190</a> · today: the measurement</p>
</div>
</div>

<style>
.landscape td { padding-top:12px !important; padding-bottom:12px !important; font-size:15px !important; line-height:1.2; white-space:nowrap; }
.landscape td:first-child { font-size:16px !important; }
.landscape td:last-child, .landscape td:last-child a { font-size:13px !important; font-style:italic; color:var(--blue); text-decoration:none; border-bottom:0; }
.two { display:grid; grid-template-columns:1fr 1.25fr; gap:18px; margin-top:20px; }
.two > div { padding:10px 16px 11px; background:var(--model-panel); border-left:3px solid var(--model-accent); }
.two h3 { margin:0 0 4px; font-size:22px; line-height:1.2; font-weight:700; letter-spacing:-.015em; color:var(--model-accent); }
.two p { margin:0; font-size:14.5px; line-height:1.35; color:var(--model-fg); }
.two a { color:var(--blue); font-style:italic; text-decoration:none; border-bottom:0; }
</style>

<!--
Here is what has been observed at colliders so far, each with its reference; I will come back to this table at the end.

Top-quark pairs at the LHC: entanglement near the production threshold, observed by ATLAS and by CMS in 2024, and CMS has measured all fifteen coefficients. The Higgs decay to two Z bosons: evidence for entanglement. Hyperon pairs at BESIII in Beijing: a Bell-type inequality violated, and a CHSH combination from a matrix with two parameters. And B mesons at Belle long before, for flavour.

[click] Quarks, bosons, hadrons. Never a pair of leptons. Leptons do not feel the strong interaction, so the state is clean and the prediction is precise. And the tau is the only lepton that decays inside the detector, so it is the only one whose spin can be read.

[click] Why had nobody extracted the spin state of a tau pair? Because of the neutrinos, as we will see. In 2025 we studied whether it could be done for tau pairs at the LHC. The answer, published in JHEP, was yes, on one condition: the neutrinos have to be inferred event by event, and we showed that machine learning can do that. That study was the prior step for what I show today. Once the method was there, the question became where the cleanest tau pairs are. And they are not at the LHC. They are at LEP.
-->
