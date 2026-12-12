---
layout: model
clicks: 3
---

# Calibration of the classifier with data

::stage::

<div class="cols" style="--cols: minmax(0, 1fr) minmax(0, 1.06fr); gap: 30px">
<div>
<MigrationMatrix />
</div>
<div>

- **Scale factors, data / simulation**
  - one per true decay and assigned label
  - efficiency on the diagonal, migration off it

<v-clicks>

- **Measured in control regions**
  - low-score and rejected events
  - event counts only: insensitive to the spin
- **<LaTeX formula="\pi^0" /> reconstruction scale factors**
  - per year and <LaTeX formula="\pi^0" /> category: 0.9 to 1.2
- **Free parameters of the fit, no priors**
  - determined together with the spin coefficients

</v-clicks>

</div>
</div>

<!--
Before the fit, one more input. The classes come from a classifier, and a classifier trained on simulation is never perfectly described by the simulation. So it has to be calibrated with data, like any identification algorithm.

The calibration is a set of scale factors, data over simulation: one for each true decay and each label the classifier can assign. On the diagonal they are efficiencies, off the diagonal migrations. The electron label is assigned 5 percent less often in data than in simulation, the rho label 10 percent less often, each known to 4 percent. A muon labelled as a pion occurs only 0.6 times as often as simulated.

[click] They are measured in control regions: events where the classifier is not confident, and events it rejects. There we use event counts only, no angles, so these regions are insensitive to the spin correlations.

[click] The neutral pion reconstruction has its own scale factors, per year and per category of the previous slide. They lie between 0.9 and 1.2.

[click] None of these factors has a prior. They are free parameters, determined in the same fit as the spin coefficients. That fit is the next slide.

Elements shown as 1 are fixed where the impact is negligible, or constrained and varied as a systematic uncertainty.
-->

<style>
.cols ul > li { font-size:17.5px; margin-bottom:10px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:14.8px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
</style>
