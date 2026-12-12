---
layout: model
clicks: 3
---

# The simulation is corrected by the data, inside the fit

::stage::

<div class="cols" style="--cols: minmax(0, 1fr) minmax(0, 1.06fr); gap: 30px">
<div>
<MigrationMatrix />
</div>
<div>

- **How often does a true decay get each label?**
  - data relative to simulation: a factor per element
  - free in the fit, with no prior

<v-clicks>

- **Measured in control regions, in the same fit**
  - events with a low classifier score: 441 bins
  - only counts, no angles: no spin information
- **The <LaTeX formula="\pi^0" /> reconstruction has its own factors**
  - one per year and per kind of <LaTeX formula="\pi^0" />: 0.9 to 1.2
- **28 sources of systematic uncertainty**
  - calibration, identification, migrations
  - backgrounds, radiation, decay modelling

</v-clicks>

</div>
</div>

<!--
The simulation is not perfect, and the fit has to know where. The most important place is the classifier. Suppose the generator says an event is a true pi-rho pair. How often does it get the pi-rho label, how often does it move to pi-pi, how often does it fail? The simulation gives an answer; the data may differ.

So each element of this matrix has a factor: data relative to simulation. The diagonal ones are free in the fit, with no prior. The electron label is right 5 percent less often than simulated, the rho label 10 percent less often, each known to 4 percent. Some off-diagonal ones are measured too: a muon labelled as a pion happens only 0.6 times as often as simulated.

[click] Where does the information come from? From control regions that are fitted at the same time. Events where the classifier is not confident, score below one half, are not thrown away. They are counted, without looking at any angle. So they carry no spin information, and they tell the fit how well the simulation describes the labels.

[click] The neutral pion has its own factors: one per year and per kind of reconstruction, two resolved photons, one merged shower, one photon only. They are between 0.9 and 1.2.

[click] On top of this there are twenty-eight sources of systematic uncertainty, each one a parameter of the fit: the detector calibrations, the identification as a function of momentum, the migrations that cannot be measured, the backgrounds, radiation, the modelling of the a1 decay. I come back to their size in the results.

Elements shown as 1 are fixed where the impact is negligible, or constrained and varied as a systematic.
-->

<style>
.cols ul > li { font-size:17.5px; margin-bottom:10px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:14.8px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
</style>
