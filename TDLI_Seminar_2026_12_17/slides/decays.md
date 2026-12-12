---
layout: model
clicks: 3
---

# Where the spin information is

::stage::

<div class="cols" style="--cols: minmax(0, 1.42fr) minmax(0, 1fr); gap: 26px">
<div>
<ChannelBars :step="$clicks" />
</div>
<div>

<v-clicks>

- **The effective analysing power is lower**
  - ideal: 1 for <LaTeX formula="\pi" /> and <LaTeX formula="\rho" />, 1/3 for a lepton
  - diluted by the detector resolution
  - by wrong labels: the classes are mixtures
  - and by the neutrino reconstruction
- **Sensitivity = events × (analysing power)²**
  - hadronic pairs: 27% of the events
  - and 79% of the sensitivity
- **Leptons carry little spin information**
  - they fix the composition and the calibration

</v-clicks>

</div>
</div>

<!--
Not all events are equal. The rows are the reconstructed classes of decay pairs, grouped. The first column is how many events each has.

[click] The second column is the analysing power of the pair, the product of the two kappas I introduced at the beginning. The dashed outline is the ideal value: one for a pair of hadronic decays, one third when one side is a lepton, one ninth for two leptons. The filled bar is what we actually have, the effective value. It is lower for three reasons. The detector has a finite resolution. The classes are mixtures: 59 percent of the rho-rho class is true rho-rho, 30 percent contains an a1. And the neutrinos are reconstructed, not measured, so the tau rest frame is smeared. All three are in the simulation and therefore in the fit; the effective value is not put in by hand, it is what the templates contain.

[click] The sensitivity goes like the number of events times the square of the analysing power. So the three hadronic pairs, a quarter of the events, carry four fifths of the information. A pion-pion event is worth about fifty lepton-lepton events.

[click] The events with leptons carry little spin information, but they are numerous and clean. In the fit they pin down the sample composition and the calibration.

These are expected values, from the fit to simulation.
-->

<style>
.cols ul > li { font-size:17px; margin-bottom:9px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:14.6px; line-height:1.55; margin-bottom:0; white-space:nowrap; }
</style>
