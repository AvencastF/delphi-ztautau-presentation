---
layout: model
clicks: 3
---

# The DELPHI open data

::stage::

<div class="cols" style="--cols: minmax(0, 1fr) minmax(0, 1fr); gap: 20px">
<div>

- **Released in full in August 2024**
  - the data, the simulated samples
  - and the simulation software

<v-clicks>

- **The DELPHI simulation runs again**
  - DELSIM, based on GEANT 3, restored in containers
  - modern event generators can be used with it
- **This analysis: 1992–1995**
  - 89.4, 91.2 and 93.0 GeV; 132 pb⁻¹
  - 2.2 million events in the leptonic stream
- **Thanks to the DELPHI collaboration**
  - and its data-preservation team
  - in particular D. Liko and U. Schwickerath

</v-clicks>

</div>
<div>
<DelphiScene />
<p class="note" style="margin-top:0; text-align:center; white-space:nowrap">A <LaTeX formula="Z\to\tau^+\tau^-" /> decay in DELPHI (illustration)</p>
</div>
</div>

<div class="src">DELPHI open data: technical note <a href="https://arxiv.org/abs/2510.18762">arXiv:2510.18762</a></div>

<!--
The DELPHI collaboration stopped taking data in 2000. In August 2024 its data were released in full as open data: the data themselves, the simulated samples, and the simulation software.

[click] The last item is what makes a new analysis possible. The detector simulation of DELPHI, called DELSIM and based on GEANT 3, has been restored and runs again in containers. So one can generate events with a modern generator and pass them through the original simulation and reconstruction.

[click] We use the data from 1992 to 1995, taken on the Z peak and two GeV on either side: 132 inverse picobarns, 2.2 million events in the leptonic stream.

[click] This would not be possible without the DELPHI collaboration and its data-preservation team, in particular Dietrich Liko and Ulrich Schwickerath, who helped us to use the data. The analysis itself is independent; it is not a result of the DELPHI collaboration.

The drawing shows what we look for: a Z decays to two taus, each tau decays within two millimetres into one charged particle, sometimes with photons, and neutrinos, the dashed lines, which leave no signal.
-->

<style>
.cols ul > li { font-size:18.5px; margin-bottom:10px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.4px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
.src a { color:var(--blue); text-decoration:none; border-bottom:0; }
</style>
