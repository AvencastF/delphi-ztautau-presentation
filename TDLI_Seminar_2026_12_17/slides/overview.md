---
layout: model
clicks: 3
---

# What I will show today

::subtitle::

A measurement on archived DELPHI data, 1992–1995 · observed results, shown publicly for the first time <span class="prelim">preliminary</span>

::stage::

<div class="cols" style="--cols: 0.92fr 1fr; gap: 26px">
<div>

<v-clicks>

- **The complete spin state** of a <LaTeX formula="\tau^+\tau^-" /> pair
  - all 15 coefficients of its spin density matrix, in one fit
  - LEP measured two combinations of them, in 1997
- **A quantum-information reading** of that state
  - entangled, steerable, Bell-nonlocal
- **What made it possible**: <EveNetMark />, a foundation model
  - pretrained for the LHC, *fine-tuned* to a detector of the 1990s
  - it infers the neutrinos that every <LaTeX formula="\tau" /> decay hides

</v-clicks>

</div>
<StateHierarchy results :step="$clicks >= 2 ? 3 : 0" />
</div>

<!--
Thank you for the invitation. Let me start from the end, so that you know where the next fifty minutes are going.

This is a measurement on data that were recorded more than thirty years ago, by the DELPHI experiment at the LEP collider at CERN. The results I show are observed results, on real data. This is the first time they are shown in public. They are preliminary, and the paper is being written.

[click] The object we measure is the spin state of a pair of tau leptons produced in the decay of a Z boson. Two spin-one-half particles: in the language of quantum information, two qubits. Their state is a four by four density matrix, fixed by fifteen real numbers. We measure all fifteen, in one fit. LEP itself measured two combinations of them, in 1997, and nothing more was done for almost thirty years.

[click] Once the state is known, we can ask the questions one asks of any two-qubit state. Is it entangled? Yes, far beyond five standard deviations. Is it steerable? Yes. Is it Bell-nonlocal, in the sense that the CHSH combination evaluated on this state exceeds two? Yes, at about five standard deviations. I will explain each of these words, and I will be careful about what the last one means and what it does not.

[click] And the reason this is possible now and was not in 1997 is a machine-learning model. EveNet is a foundation model for collision events, which we pretrained on simulated LHC collisions. Here it is fine-tuned to a different collider, a different detector and a different energy. Its main job is to infer the neutrinos, which escape in every tau decay and which carry the information we need.

Most of you do not work on colliders. So I will not assume that you know LEP, or how a detector works, or what a tau decay looks like. I will build it up.
-->
