---
layout: model
---

# LEP and the DELPHI detector

::stage::

<div class="cols" style="--cols: minmax(0, 0.9fr) minmax(0, 1.2fr); gap: 26px">
<div>

- **LEP: the <LaTeX formula="e^+e^-" /> collider at CERN**
  - a 27 km ring; data from 1989 to 2000
  - collision energies from 91 to 209 GeV
  - until 1995: at the <LaTeX formula="Z" /> mass, 91 GeV
- **Four experiments**
  - ALEPH, DELPHI, L3, OPAL
  - about 4 million <LaTeX formula="Z" /> decays each
- **Clean events**
  - the collision energy is known
  - one collision at a time
- **DELPHI: a general-purpose detector**
  - layers around the collision point
  - each particle type stops in a different layer

</div>
<div>
<DelphiLayers />
<p class="note" style="margin-top:8px; white-space:nowrap">Si: silicon vertex detector. TPC: time projection chamber. RICH: Cherenkov detector.<br>HPC: electromagnetic calorimeter. HCAL: hadron calorimeter. Schematic, not to scale.</p>
</div>
</div>

<!--
LEP was the Large Electron-Positron collider at CERN, in the 27 kilometre tunnel that today holds the LHC. It took data from 1989 to 2000, with collision energies from 91 to 209 GeV. Until 1995 the energy was set on the mass of the Z boson, 91 GeV; this phase is called LEP1.

There were four experiments around the ring: ALEPH, DELPHI, L3 and OPAL. Each recorded about four million Z decays.

For our purpose an electron-positron collider has two advantages over the LHC. The collision energy is known: two point-like particles with known energies. And there is one collision at a time, with nothing else on top of it.

DELPHI was a general-purpose detector: a cylinder about ten metres long and ten metres across, built in layers around the collision point. The drawing goes from the beam outwards. First the tracking: a silicon vertex detector and a large time projection chamber, in a magnetic field of 1.2 tesla. A charged particle leaves a curved track there, which gives its momentum, and the ionisation along the track helps to tell which particle it is. Then a ring-imaging Cherenkov detector, which was special to DELPHI. Then the electromagnetic calorimeter, called HPC: electrons and photons stop there and deposit their energy. Outside the coil, the hadron calorimeter stops the pions. Muons pass through everything and are seen in chambers at the very outside. Neutrinos leave no signal at all.

For a tau decay we need three things from this: the track of the charged particle, the photons from the neutral pion, and the identification of electrons, muons and pions.
-->

<style>
.cols ul > li { font-size:18.5px; margin-bottom:9px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.4px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
</style>
