---
layout: model
clicks: 3
---

# What I will show today <span class="prelim">preliminary</span>

::stage::

<div class="cols" style="--cols: 0.86fr 1fr; gap: 24px">
<div>

<v-clicks>

- **The complete spin state** of a <LaTeX formula="\tau^+\tau^-" /> pair
  - all 15 coefficients of its spin density matrix
  - measured together, in one fit
  - LEP, 1997: two combinations of the nine correlations
- **A quantum-information reading**
  - entangled, steerable, Bell-nonlocal
- **What made it possible**: <EveNetMark />
  - a foundation model, pretrained for the LHC
  - *fine-tuned* to a detector of the 1990s
  - it infers the neutrinos every <LaTeX formula="\tau" /> decay hides

</v-clicks>

<p class="note" style="margin-top:14px; white-space:nowrap">Independent analysis of DELPHI open data, 1992–1995.<br>Not a DELPHI collaboration result. First public results.</p>

</div>
<StateHierarchy results :step="$clicks >= 2 ? 3 : 0" />
</div>

<!--
Thank you for the invitation. Let me start from the end, so that you know where the next forty-five minutes are going.

This is a measurement on data recorded more than thirty years ago by the DELPHI experiment at the LEP collider at CERN. The results are observed results, on real data, shown in public for the first time. They are preliminary, and the paper is being written. One thing to be clear about from the start: the data are the DELPHI archive, released as open data by CERN. This is an independent analysis. It is not a result of the DELPHI collaboration, which has nothing to do with it; I lead the project.

[click] We measure the spin state of a pair of tau leptons from the decay of a Z boson. Two spin-one-half particles: two qubits. Their state is fixed by fifteen real numbers, and we measure all fifteen in one fit. Of the nine spin correlations among them, LEP measured two combinations, in 1997.

[click] Once the state is known, we ask the questions one asks of any two-qubit state. It is entangled, far beyond five standard deviations. It is steerable. And it is Bell-nonlocal, at four to five standard deviations depending on the expression. I will explain each word, and be careful about what the last one means.

[click] What makes this possible now is a machine-learning model: EveNet, a foundation model for collision events, pretrained on simulated LHC collisions and fine-tuned here to a detector of the 1990s. Its main job is to infer the neutrinos, which escape in every tau decay.

Most of you do not work on colliders, so I will build everything up.
-->

<style>
.cols ul > li { font-size:18.5px; margin-bottom:11px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.4px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
</style>
