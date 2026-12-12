---
layout: model
clicks: 3
---

# The <LaTeX formula="\rho" /> decay and its <LaTeX formula="\pi^0" />

::stage::

<div class="cols" style="--cols: minmax(0, 1fr) minmax(0, 1.28fr); gap: 28px">
<div>

- **<LaTeX formula="\tau\to\rho\nu\to\pi^\pm\pi^0\nu" />: 57% of the events have one**
  - the classes <LaTeX formula="\pi\rho" />, <LaTeX formula="\rho\rho" /> and <LaTeX formula="\ell\rho" />
- **Two ways to analyse it**
  - the <LaTeX formula="\rho" /> direction alone: <LaTeX formula="\kappa=0.46" />
  - <LaTeX formula="\pi^\pm" /> and <LaTeX formula="\pi^0" /> separately: <LaTeX formula="\kappa=1" />
  - worth a factor 2.45 in data

<v-clicks>

- **The <LaTeX formula="\pi^0" /> gives two photons**
  - at these energies they often merge
- **Each case is treated separately**
  - with its own calibration factor in the fit
- **No neutral energy at all**
  - the event goes to the control region

</v-clicks>

</div>
<div>
<RhoModes :step="$clicks" />
</div>
</div>

<!--
The rho decay deserves its own slide, because most of the information goes through it. The tau decays to a rho and a neutrino, and the rho to a charged pion and a neutral pion. The classes pi-rho, rho-rho and lepton-rho together are 57 percent of the events.

There are two ways to use a rho. One can take the direction of the rho as a whole; then the analysing power is 0.46. Or one can use the charged and the neutral pion separately, with the polarimeter vector I showed at the beginning; then it is one. In units of data, going from the first to the second is worth a factor 2.45. So we want the neutral pion.

[click] The neutral pion decays to two photons. When both photons are resolved in the calorimeter we have everything. But at these energies the two photons are close, and often they merge into a single shower. Then we impose the pion mass. The pair analysing power of the pi-rho class is 0.67 and 0.66 in these two cases.

[click] Sometimes only one photon is found. And sometimes no pion candidate is built at all, but there is neutral energy within 20 degrees of the track; we then use the summed neutral momentum as a stand-in. These give 0.59 and 0.55. Lower, but still far above the direction alone.

[click] Each of these cases has its own calibration factor in the fit, per year, because the simulation does not describe their rates equally well. And when there is no neutral energy at all, the event is not used for the spin; it goes to the control region.

Numbers: effective pair analysing power of the pi+ rho- class, by pi0 category, from the 8 December update.
-->

<style>
.cols ul > li { font-size:17px; margin-bottom:9px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:14.6px; line-height:1.55; margin-bottom:0; white-space:nowrap; }
</style>
