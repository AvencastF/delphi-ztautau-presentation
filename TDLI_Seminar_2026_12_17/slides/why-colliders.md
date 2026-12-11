---
layout: model
clicks: 2
---

# Entanglement at high energy

::subtitle::

Quantum correlations are well tested with photons and atoms at eV energies; colliders reach <LaTeX formula="10^{11}" /> eV

::stage::

<div class="cols top" style="--cols: 300px minmax(0, 1fr); gap: 20px">
<div>

- **A different regime**
  - relativistic, unstable particles
- **No polarisers**
  - the decay is the measurement

<v-clicks>

- **Seen in quarks, bosons, hadrons**
  - never in a pair of leptons
- **<LaTeX formula="\tau" /> pairs: feasible**, on one condition
  - my LHC study: <a href="https://doi.org/10.1007/JHEP04(2026)190">JHEP 04 (2026) 190</a>
  - infer the neutrinos with machine learning
  - today: the measurement, at LEP

</v-clicks>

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
.landscape td:nth-child(1), .landscape td:nth-child(2), .landscape td:nth-child(4) { white-space:nowrap; }
.landscape td { padding-top:9px !important; padding-bottom:9px !important; font-size:13.4px !important; line-height:1.2; white-space:nowrap; }
.landscape td:first-child { font-size:14.5px !important; }
.cols > div:first-child ul > li { font-size:17.5px; margin-bottom:10px; }
.cols > div:first-child ul ul > li { font-size:15px; }
</style>

<div class="src">ATLAS, Nature 633 (2024) 542 · CMS, RPP 87 (2024) 117801; PRD 110 (2024) 112016 · ATLAS, PRL 137 (2026) 111804 · BESIII, Nat. Commun. 16 (2025) 4948; Sci. Bull. 71 (2026) 4404 · Belle, PRL 99 (2007) 131802</div>

<!--
Why would one study entanglement at a collider at all? In quantum optics these things are tested with exquisite control. Photons, atoms, superconducting circuits, at energies of electron-volts, with detectors that one can rotate at will.

At a collider everything is different. The energy is ten or eleven orders of magnitude higher. The particles are relativistic and unstable. They are produced by the weak or the strong interaction. So the first motivation is simply that it is a regime where quantum mechanics had not been tested in this way.

The second point is a limitation, and I want you to keep it in mind for the whole talk. We have no polarisers. We cannot choose a measurement axis. The particle decays by itself, and the directions of its decay products tell us, statistically, where its spin was pointing. The decay is the measurement.

[click] Here is what has been observed so far. For top-quark pairs at the LHC, ATLAS and CMS observed entanglement near the production threshold in 2024, and CMS measured the full set of coefficients and found entanglement at high mass at 6.7 sigma. For the Higgs decay to two Z bosons, ATLAS has strong evidence, 4.7 sigma. BESIII in Beijing, with pairs of Lambda hyperons, has violated a Bell-type inequality at 5.2 sigma, and from a spin matrix with two parameters finds a CHSH violation at 3.7 sigma. And long before, Belle established flavour entanglement of B meson pairs.

Quarks, bosons, hadrons. There is no measurement for a pair of leptons. Leptons do not feel the strong interaction, so the state is clean and the prediction is precise. And the tau is the only lepton that decays inside the detector, so it is the only one whose spin can be read.

[click] Why had nobody done it? Because of the neutrinos, as we will see. In 2025 we studied whether it could be done for tau pairs at the LHC. The answer, published in JHEP, was yes, on one condition: the neutrinos have to be inferred event by event, and we showed that machine learning can do that. That study was the prior step for what I show today. Once the method was there, the question became where the cleanest tau pairs are. And they are not at the LHC. They are at LEP.
-->
