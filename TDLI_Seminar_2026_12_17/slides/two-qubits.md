---
layout: model
clicks: 4
---

# The spin density matrix

::stage::

<div class="eq"><LaTeX block formula="\rho=\tfrac14\Big(\mathbb 1\otimes\mathbb 1+\sum_i B^+_i\,\sigma_i\otimes\mathbb 1+\sum_j B^-_j\,\mathbb 1\otimes\sigma_j+\sum_{ij}C_{ij}\,\sigma_i\otimes\sigma_j\Big)" /></div>

<div class="cols top" style="--cols: 1.3fr 1fr; gap: 30px; height:auto">
<div>

- **The <LaTeX formula="\tau" />**: a heavy lepton, spin ½: one qubit
- **Two from one <LaTeX formula="Z" />**: a <LaTeX formula="4\times4" /> density matrix, 15 real numbers

<v-clicks>

- **<LaTeX formula="\mathbf B^\pm=\langle\boldsymbol\sigma\rangle" />**: the polarisation of each <LaTeX formula="\tau" />, 3 + 3 numbers
- **<LaTeX formula="C_{ij}=\langle\sigma_i\otimes\sigma_j\rangle" />**: the correlation of the two spins, 9 numbers
- **Entanglement, Bell tests: all functions of the 15**

</v-clicks>

</div>
<div>

<TauAxes />
<p class="basis">the helicity basis</p>

</div>
</div>

<div v-click="4">
<p class="key"><LaTeX formula="C_{ii}=+1" />: the two spins, measured along axis <i>i</i>, are always equal · <LaTeX formula="-1" />: always opposite · 0: unrelated</p>
<div class="examples">
<div><h4>No correlation</h4><div class="st">one spin tells nothing about the other</div><div class="chips"><i><small>C<sub>nn</sub></small>0</i><i><small>C<sub>rr</sub></small>0</i><i><small>C<sub>kk</sub></small>0</i></div><span>along any axis: nothing</span></div>
<div><h4>Classical correlation</h4><div class="st">half the pairs ↑↑, half ↓↓, along <i>k</i></div><div class="chips"><i><small>C<sub>nn</sub></small>0</i><i><small>C<sub>rr</sub></small>0</i><i><small>C<sub>kk</sub></small>+1</i></div><span>equal along <i>k</i>; along <i>n</i> or <i>r</i>: nothing</span></div>
<div class="q"><h4>Maximally entangled</h4><div class="st"><LaTeX formula="\tfrac{1}{\sqrt2}\big(|{\uparrow\uparrow}\rangle+|{\downarrow\downarrow}\rangle\big)" /></div><div class="chips"><i><small>C<sub>nn</sub></small>+1</i><i><small>C<sub>rr</sub></small>−1</i><i><small>C<sub>kk</sub></small>+1</i></div><span>correlated along <b>every</b> axis · entangled as soon as <LaTeX formula="|C_{nn}|+|C_{rr}|+|C_{kk}|>1" /></span></div>
</div>
</div>

<style>
.examples { display:grid; grid-template-columns:repeat(3, 1fr); gap:14px; margin-top:0; }
.examples > div { display:flex; flex-direction:column; gap:3px; padding:8px 14px 9px; border-radius:8px; background:var(--model-panel); border-top:2.5px solid var(--model-muted); font-size:15.5px; }
.examples > div.q { border-top-color:var(--task-cls); }
.examples h4 { margin:0; font-size:11.5px; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:var(--model-muted); }
.examples .q h4 { color:var(--task-cls); }
.examples span { font-size:12.5px; line-height:1.3; color:var(--model-muted); }
.examples .st { font-size:14px; color:var(--model-fg); min-height:22px; }
.chips { display:flex; gap:6px; margin:2px 0 3px; }
.chips i { flex:1; display:flex; align-items:baseline; justify-content:center; gap:6px; padding:3px 0; border-radius:5px; background:color-mix(in srgb, var(--model-muted) 13%, transparent); font-style:normal; font-size:17px; font-weight:700; color:var(--model-fg); font-variant-numeric:tabular-nums; }
.q .chips i { background:color-mix(in srgb, var(--task-cls) 16%, transparent); color:var(--task-cls); }
.chips small { font-size:11px; font-weight:500; font-style:italic; color:var(--model-muted); }
.chips sub { font-size:8.5px; }
.axes { max-width:215px; margin:-8px auto -6px; }
.basis { margin:0 0 4px; text-align:center; font-size:12.5px; font-weight:650; letter-spacing:.07em; text-transform:uppercase; color:var(--model-muted); }
.key { margin:0 0 6px; font-size:14px; color:var(--model-fg); }
.eq { font-size:15px !important; margin:0 0 6px !important; padding:4px 14px !important; }
.cols ul > li { font-size:16.5px; margin-bottom:7px; }
.cols ul ul > li { font-size:14px; }
</style>

<!--
The fifteen numbers together are the spin density matrix of the pair. Recall the system: an electron and a positron annihilate into a Z boson, and the Z decays into a tau plus and a tau minus. The tau is a heavy lepton, the heaviest of the three: spin one half, about 3500 times the electron mass. A spin one half is a qubit. So we have two qubits, produced together from a spin-one parent.

The most general state of two qubits is a four by four density matrix: sixteen real parameters, minus one for the normalisation. Fifteen. Written in the basis of Pauli matrices it has this form, and the coefficients are all there is to know.

[click] The vectors B plus and B minus are the expectation values of the spin of each tau taken alone: the polarisations. Three numbers each.

[click] The matrix C is the correlation between the two spins: if the tau plus spin points along axis i, where does the tau minus spin tend to point? Nine numbers.

[click] If one knows these fifteen, one knows the state. Whether it is entangled, whether it violates a Bell inequality, its entropy: all of these are functions of the fifteen numbers.

One needs axes to write the components. We use the standard choice of the field, the helicity basis, defined event by event. k is the flight direction of the tau plus. r lies in the plane made by the beam and the tau, perpendicular to k. n is normal to that plane.

[click] What does a correlation matrix look like? Three examples, showing only its diagonal: the three numbers C n n, C r r, C k k. The meaning of each number is simple. Plus one: if I measure both spins along that axis, I always find them equal. Minus one: always opposite. Zero: unrelated.

First, no correlation: one spin tells nothing about the other, and all three are zero.

Second, a classical correlation. Suppose half of the pairs are produced with both spins up along k, and the other half with both down. Measured along k they are always equal: C k k is one. But measured along n or r, there is nothing: zero and zero. A correlation along one axis only can always be explained this way.

Third, a maximally entangled state: the superposition, not the mixture, of up-up and down-down. Along k, the spins are again always equal. But now they are also perfectly correlated along the two other axes: equal along n, opposite along r. The spins are correlated whatever axis one chooses, and no assignment of definite spin directions to the two particles can do that. This is the extreme case, with all three at their maximum. A state does not need to go that far to be entangled: for unpolarised spins it is entangled as soon as the three absolute values add up to more than one. The classical mixture sits exactly at one. That sum, minus one, is the entanglement witness we will use.

So the task is clear: measure B plus, B minus and C.
-->
