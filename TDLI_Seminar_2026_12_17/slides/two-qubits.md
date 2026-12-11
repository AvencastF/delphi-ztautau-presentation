---
layout: model
clicks: 3
---

# A <LaTeX formula="\tau" /> pair is a two-qubit system

::subtitle::

<LaTeX formula="e^+e^-\to Z\to\tau^+\tau^-" /> · the most general spin state of two spin-½ particles

::stage::

<div class="eq"><LaTeX block formula="\rho=\tfrac14\Big(\mathbb 1\otimes\mathbb 1+\sum_i B^+_i\,\sigma_i\otimes\mathbb 1+\sum_j B^-_j\,\mathbb 1\otimes\sigma_j+\sum_{ij}C_{ij}\,\sigma_i\otimes\sigma_j\Big)" /></div>

<div class="cols top" style="--cols: 1.25fr 1fr; gap: 30px; height:auto">
<div>

<v-clicks>

- **<LaTeX formula="\mathbf B^+,\ \mathbf B^-" />**: the polarisation of each <LaTeX formula="\tau" />
  - 3 + 3 numbers
- **<LaTeX formula="C_{ij}" />**: the correlation between the two spins
  - 9 numbers
- **15 real numbers** fix the state completely
  - everything else is a function of them: entanglement, Bell combinations, entropy

</v-clicks>

</div>
<div>

<TauAxes />
<p class="note">Axes defined event by event from the beam and the <LaTeX formula="\tau^+" /> direction.</p>

</div>
</div>

<!--
Here is the system. An electron and a positron annihilate into a Z boson, and the Z decays into a tau plus and a tau minus. The tau is a heavy copy of the electron: spin one half, about 3500 times the electron mass. So we have two spin-one-half particles produced together, from a spin-one parent. Two qubits.

The most general state of two qubits is a four by four density matrix. Written in the basis of Pauli matrices it has this form, and the coefficients are all there is to know.

[click] The vectors B plus and B minus are the polarisations of the two taus taken one at a time. Three numbers each.

[click] The matrix C is the correlation between the two spins: if the tau plus spin points along axis i, where does the tau minus spin tend to point? Nine numbers.

[click] Fifteen real numbers in total. If one knows these fifteen, one knows the state. Whether it is entangled, whether it violates a Bell inequality, its entropy: all of these are functions of the fifteen numbers.

One needs axes to write the components. We use the standard choice of the field, defined event by event. k is the flight direction of the tau plus. r lies in the plane made by the beam and the tau, perpendicular to k. n is normal to that plane.

So the task is clear: measure B plus, B minus and C.
-->
