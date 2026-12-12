---
layout: model
clicks: 4
---

# A <LaTeX formula="\tau" /> pair is a two-qubit system

::stage::

<div class="eq"><LaTeX block formula="\rho=\tfrac14\Big(\mathbb 1\otimes\mathbb 1+\sum_i B^+_i\,\sigma_i\otimes\mathbb 1+\sum_j B^-_j\,\mathbb 1\otimes\sigma_j+\sum_{ij}C_{ij}\,\sigma_i\otimes\sigma_j\Big)" /></div>

<div class="cols top" style="--cols: 1.3fr 1fr; gap: 30px; height:auto">
<div>

- **The <LaTeX formula="\tau" />**: a heavy electron, spin ½: one qubit
  - two from <LaTeX formula="e^+e^-\to Z\to\tau^+\tau^-" />: a <LaTeX formula="4\times4" /> density matrix, <LaTeX formula="16-1=15" /> real numbers

<v-clicks>

- **<LaTeX formula="\mathbf B^\pm=\langle\boldsymbol\sigma\rangle" />**: the polarisation of each <LaTeX formula="\tau" />, 3 + 3 numbers
- **<LaTeX formula="C_{ij}=\langle\sigma_i\otimes\sigma_j\rangle" />**: the correlation of the two spins, 9 numbers
- **Everything else is a function of the 15**: entanglement, Bell combinations, entropy

</v-clicks>

</div>
<div>

<TauAxes />
<p class="note" style="margin-top:2px">Axes defined event by event: <i>k</i> along the <LaTeX formula="\tau^+" />, <i>r</i> in the plane of the beam and the <LaTeX formula="\tau" />, <i>n</i> normal to it.</p>

</div>
</div>

<div class="examples" v-click="4">
<div><h4>No correlation</h4><LaTeX formula="C_{ij}=B^+_i\,B^-_j" /><span>a product state: each spin on its own</span></div>
<div><h4>Classical correlation</h4><LaTeX formula="C=\mathrm{diag}(0,\,0,\,1)" /><span>a mixture of ↑↑ and ↓↓ along one axis</span></div>
<div class="q"><h4>Entangled</h4><LaTeX formula="C=\mathrm{diag}(1,\,-1,\,1)" /><span>a Bell state: correlated along every axis</span></div>
</div>

<style>
.examples { display:grid; grid-template-columns:repeat(3, 1fr); gap:14px; margin-top:4px; }
.examples > div { display:flex; flex-direction:column; gap:3px; padding:8px 14px 9px; border-radius:8px; background:var(--model-panel); border-top:2.5px solid var(--model-muted); font-size:15.5px; }
.examples > div.q { border-top-color:var(--task-cls); }
.examples h4 { margin:0; font-size:11.5px; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:var(--model-muted); }
.examples .q h4 { color:var(--task-cls); }
.examples span { font-size:12.5px; color:var(--model-muted); }
.axes { max-width:270px; margin:-6px auto 0; }
.eq { font-size:15px !important; margin:0 0 6px !important; padding:4px 14px !important; }
.cols ul > li { font-size:16.5px; margin-bottom:7px; }
.cols ul ul > li { font-size:14px; }
</style>

<!--
Here is the system. An electron and a positron annihilate into a Z boson, and the Z decays into a tau plus and a tau minus. The tau is a heavy copy of the electron: spin one half, about 3500 times the electron mass. A spin one half is a qubit. So we have two qubits, produced together from a spin-one parent.

The most general state of two qubits is a four by four density matrix: sixteen real parameters, minus one for the normalisation. Fifteen. Written in the basis of Pauli matrices it has this form, and the coefficients are all there is to know.

[click] The vectors B plus and B minus are the expectation values of the spin of each tau taken alone: the polarisations. Three numbers each.

[click] The matrix C is the correlation between the two spins: if the tau plus spin points along axis i, where does the tau minus spin tend to point? Nine numbers.

[click] If one knows these fifteen, one knows the state. Whether it is entangled, whether it violates a Bell inequality, its entropy: all of these are functions of the fifteen numbers.

One needs axes to write the components. We use the standard choice of the field, defined event by event. k is the flight direction of the tau plus. r lies in the plane made by the beam and the tau, perpendicular to k. n is normal to that plane.

[click] Three examples to fix ideas. If the two spins know nothing about each other, C is just the product of the two polarisations. If they are correlated classically, sometimes both up and sometimes both down along one axis, C has a single non-zero element. And for an entangled Bell state, the spins are correlated along every axis at once: the diagonal is full. Keep this last pattern in mind: a correlation along one axis is classical, correlations along all three are not.

So the task is clear: measure B plus, B minus and C.
-->
