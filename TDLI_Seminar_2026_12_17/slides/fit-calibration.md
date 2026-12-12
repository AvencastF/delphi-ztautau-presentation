---
layout: model
clicks: 3
---

# Calibration of the classifier with data

::stage::

<div class="why">
<div class="w a"><i>Why</i><b>Identification inputs</b><p><LaTeX formula="dE/dx" />, calorimeter showers, muon hits</p><p>not perfectly described by the simulation</p></div>
<div class="w b" v-click="1"><i>Consequence</i><b>Wrong class composition</b><p>each class is a mixture of true decays</p><p>a wrong mixture biases the spin coefficients</p></div>
<div class="w c" v-click="2"><i>Idea</i><b>Scale factors, data / simulation</b><p>as for any tagging algorithm</p><p>one per true decay and assigned label</p></div>
</div>

<div class="cols low" style="--cols: minmax(0, 1fr) minmax(0, 1fr); gap: 30px" v-click="3">
<div>
<MigrationMatrix />
</div>
<div>

- **Measured in control regions**
  - low-score and rejected events
  - event counts only: insensitive to the spin
- **<LaTeX formula="\pi^0" /> reconstruction scale factors**
  - per year and <LaTeX formula="\pi^0" /> category: 0.9 to 1.2
- **Free parameters of the fit, no priors**
  - determined together with the spin coefficients

</div>
</div>

<!--
Before the fit, one more input, and I should say why it is needed.

The classifier uses identification inputs: the energy loss in the TPC, the shape of the calorimeter showers, the hits in the muon chambers. These are exactly the quantities a detector simulation describes least well. So the rate at which the classifier assigns each label is not the same in data and in simulation.

[click] Why does that matter for a spin measurement? Each reconstructed class is a mixture of true decays: the pion class contains some rho decays where the neutral pion was lost, some kaons, some a1. Each true decay has its own analysing power. If the simulation predicts the wrong mixture, the templates have the wrong analysing power, and the spin coefficients come out biased.

[click] The idea is the standard one for any tagging algorithm, for example b-tagging at the LHC: measure scale factors, data over simulation. Here there is one for each true decay and each label the classifier can assign.

[click] This is the result. On the diagonal the factors are efficiencies, off the diagonal migrations. The electron label is assigned 5 percent less often in data than in simulation, the rho label 10 percent less often, each known to 4 percent. A muon labelled as a pion occurs only 0.6 times as often as simulated.

They are measured in control regions: events where the classifier is not confident, and events it rejects. There we use event counts only, no angles, so these regions are insensitive to the spin correlations. The neutral pion reconstruction has its own scale factors, per year and per category of the previous slide. None of these factors has a prior; they are free parameters, determined in the same fit as the spin coefficients. That fit is the next slide.

Elements shown as 1 are fixed where the impact is negligible, or constrained and varied as a systematic uncertainty.
-->

<style>
.why { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:14px; margin-bottom:20px; }
.why .w { min-width:0; overflow:hidden; padding:10px 14px 12px; border-radius:8px; background:var(--model-panel); border-top:3px solid var(--ink); }
.why .b { border-top-color:var(--model-accent); } .why .c { border-top-color:var(--task-cls); }
.why i { display:block; font-style:normal; font-size:11px; font-weight:700; letter-spacing:.07em; text-transform:uppercase; color:var(--model-muted); }
.why b { display:block; margin:1px 0 4px; font-size:17px; color:var(--ink); white-space:nowrap; } .why .b b { color:var(--model-accent); } .why .c b { color:var(--task-cls); }
.why p { margin:0; font-size:13.2px; line-height:1.5; color:var(--model-fg); white-space:nowrap; }
.cols.low { height:auto; }
.cols ul > li { font-size:16.5px; margin-bottom:8px; white-space:nowrap; }
.cols ul ul { margin-top:2px; }
.cols ul ul > li { font-size:14.2px; line-height:1.5; margin-bottom:0; white-space:nowrap; }
</style>
