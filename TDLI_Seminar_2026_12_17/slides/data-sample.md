---
layout: model
clicks: 2
---

# The data sample

::stage::

<div class="cols" style="--cols: minmax(0, 1.08fr) minmax(0, 1fr); gap: 26px">
<div>
<LumiChart />
<p class="note" style="margin-top:2px; text-align:center; white-space:nowrap">1992 to 1995: 132 <LaTeX formula="{\rm pb}^{-1}" /> at three energies around the Z mass</p>
</div>
<div>

- **The leptonic stream, in long DST format**
  - 2.2 million events with few charged particles
  - the stream and format of the DELPHI <LaTeX formula="\tau" /> analyses
  - public on the <a href="https://opendata.cern.ch/">CERN Open Data portal</a>

<v-clicks>

- **Good-run list: a run is kept if**
  - it has a valid luminosity record
  - the vertex detector and the TPC were fully working
  - the HPC, the HCAL and the muon chambers were working
- **138.5 <LaTeX formula="{\rm pb}^{-1}" /> recorded, 132.1 <LaTeX formula="{\rm pb}^{-1}" /> kept**
  - the same list defines the luminosity of the simulation

</v-clicks>

</div>
</div>

<!--
This is the sample. Four years of data, 1992 to 1995. In 1992 and 1994 LEP ran on the Z peak; in 1993 and 1995 it also ran about two GeV below and above, to scan the resonance. The bars show the luminosity we use, per year and energy: 132 inverse picobarns in total.

We take what DELPHI called the leptonic stream: events with few charged particles, about 2.2 million. It is stored in the long DST format. This is the stream and the format the DELPHI tau analyses used, and it is public on the CERN Open Data portal.

[click] Not every run is used. A run is kept if the luminosity was measured, if the tracking detectors, the vertex detector and the TPC, were fully working, and if the barrel calorimeters and the muon chambers were working, because every decay we identify uses them. The run-quality flags come from DELPHI's own records; the thresholds are our choice.

[click] This removes about five percent: from 138.5 to 132.1 inverse picobarns. The simulation is normalised to this luminosity, year by year and energy by energy.

Numbers per point (pb-1): 1992 22.88; 1993 9.56 / 15.18 / 9.89; 1994 43.56; 1995 8.42 / 13.46 / 9.14.
-->

<style>
.cols ul > li { font-size:18.5px; margin-bottom:12px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.4px; line-height:1.62; margin-bottom:0; white-space:nowrap; }
.cols a { color:var(--blue); text-decoration:none; border-bottom:0; }
</style>
