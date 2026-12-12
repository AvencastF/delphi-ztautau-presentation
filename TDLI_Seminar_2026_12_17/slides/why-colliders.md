---
layout: model
clicks: 2
---

# Entanglement at high energy

::stage::

<div class="versus">
<div>
<h4>Table-top experiments</h4>
<p><b>eV</b> · photons, atoms, circuits · stable</p>
<p>the experimenter <b>chooses the measurement</b>: polarisers, set at will</p>
<p>result: a Bell test with chosen settings</p>
</div>
<div class="hep">
<h4>Colliders</h4>
<p><b><LaTeX formula="10^{11}" /> eV</b> · relativistic, <b>unstable</b> particles</p>
<p>no polariser: <b>the decay is the measurement</b>, its direction follows the spin</p>
<p>result: the <b>spin state</b>, reconstructed from many decays</p>
</div>
</div>

<div class="cols top" style="--cols: 268px minmax(0, 1fr); gap: 22px; height:auto; margin-top:12px">
<div>

<v-click at="1">

- **Seen so far** in quarks, bosons, hadrons
  - never in a pair of leptons

</v-click>
<v-click at="2">

- **<LaTeX formula="\tau" /> pairs: feasible**, if the neutrinos are inferred
  - my LHC study: <a href="https://doi.org/10.1007/JHEP04(2026)190">JHEP 04 (2026) 190</a>
  - today: the measurement, at LEP

</v-click>

</div>
<div class="tight landscape" v-click="1">

| System | Experiment | Observed | Signif. |
|---|---|---|---|
| <LaTeX formula="t\bar t" /> quarks | ATLAS, CMS <small>2024</small> | entanglement, near threshold | <LaTeX formula="> 5\sigma,\ 5.1\sigma" /> |
| <LaTeX formula="t\bar t" /> quarks | CMS <small>2024</small> | entanglement, from all 15 coefficients | <LaTeX formula="6.7\sigma" /> |
| <LaTeX formula="H\to ZZ^*" /> bosons | ATLAS <small>2026</small> | entanglement of the <LaTeX formula="Z" /> pair | <LaTeX formula="4.7\sigma" /> |
| <LaTeX formula="\Lambda\bar\Lambda" /> hyperons | BESIII <small>2025</small> | a Bell-type inequality violated | <LaTeX formula="5.2\sigma" /> |
| <LaTeX formula="\Lambda\bar\Lambda" /> hyperons | BESIII <small>2026</small> | CHSH violated, 2-parameter matrix | <LaTeX formula="3.7\sigma" /> |
| <LaTeX formula="B^0\bar B^0" /> mesons | Belle <small>2007</small> | flavour entanglement | <LaTeX formula="13\sigma" /> |
| <LaTeX formula="\tau^+\tau^-" /> leptons | <span class="win">this work</span> | <span class="win">the complete spin state</span> | |

</div>
</div>

<style>
.versus { display:grid; grid-template-columns:1fr 1fr; gap:14px; }
.versus > div { padding:8px 14px 9px; border-radius:8px; background:var(--model-panel); border-top:2.5px solid var(--model-muted); }
.versus > div.hep { border-top-color:var(--model-accent); }
.versus h4 { margin:0 0 3px; font-size:12px; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:var(--model-muted); }
.versus .hep h4 { color:var(--model-accent); }
.versus p { margin:0; font-size:14px; line-height:1.36; color:var(--model-fg); }
.versus p b { font-weight:650; }
.landscape td { padding-top:6px !important; padding-bottom:6px !important; font-size:13px !important; line-height:1.2; white-space:nowrap; }
.landscape td:first-child { font-size:14px !important; }
.cols > div:first-child ul > li { font-size:16.5px; margin-bottom:10px; }
.cols > div:first-child ul ul > li { font-size:14.5px; }
</style>

<div class="src">ATLAS, Nature 633 (2024) 542 · CMS, RPP 87 (2024) 117801; PRD 110 (2024) 112016 · ATLAS, PRL 137 (2026) 111804 · BESIII, Nat. Commun. 16 (2025) 4948; Sci. Bull. 71 (2026) 4404 · Belle, PRL 99 (2007) 131802</div>

<!--
Before the state itself, one minute on why anyone would ask this question at a collider. Compare the two worlds.

On the left, the table-top experiments of quantum optics. Photons, atoms, superconducting circuits, at energies of electron-volts. The particles are stable, and the experimenter chooses what to measure: a polariser is set at an angle, at will. The result is a Bell test with chosen settings.

On the right, a collider. The energy is eleven orders of magnitude higher. The particles are relativistic and unstable. And, the point to keep in mind for the whole talk: we have no polarisers. We cannot choose a measurement axis. The particle decays by itself, and the direction of its decay products follows, statistically, the direction of its spin. The decay is the measurement. What we obtain is not a Bell test with settings. It is the spin state itself, reconstructed from many decays.

[click] Here is what has been observed so far; I will come back to this table at the end. Top-quark pairs at the LHC: entanglement, observed by ATLAS and CMS in 2024. Hyperon pairs at BESIII in Beijing: a Bell-type inequality violated. The Higgs decay to two Z bosons, and B mesons long before.

Quarks, bosons, hadrons. There is no measurement for a pair of leptons. Leptons do not feel the strong interaction, so the state is clean and the prediction is precise. And the tau is the only lepton that decays inside the detector, so it is the only one whose spin can be read.

[click] Why had nobody extracted the spin state of a tau pair? Because of the neutrinos, as we will see. In 2025 we studied whether it could be done for tau pairs at the LHC. The answer, published in JHEP, was yes, on one condition: the neutrinos have to be inferred event by event, and we showed that machine learning can do that. That study was the prior step for what I show today. Once the method was there, the question became where the cleanest tau pairs are. And they are not at the LHC. They are at LEP.
-->
