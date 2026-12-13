---
layout: model
clicks: 3
---

# Interpretation and limitations

::stage::

<div class="g4">
<div class="rp card"><b>Measured quantity</b><p>spin density matrix of the <LaTeX formula="\tau^+\tau^-" /> pair</p><p>spins analysed by the decays</p><p><strong>measurement axes not chosen</strong> by the experiment</p><p><strong>not a loophole-free Bell test</strong></p></div>
<div class="rp card" v-click="1"><b>Model dependence</b><p>15 coefficients unconstrained; <strong>SM not assumed</strong></p><p>spin analysers (<LaTeX formula="\tau" /> decay dynamics) from simulation</p><p>compatible with the SM: all coefficients within <LaTeX formula="2\sigma" /></p></div>
<div class="rp card" v-click="2"><b>Significance</b><p>pseudo-experiments: <LaTeX formula="k" />–<LaTeX formula="r" />, combination, optimal CHSH</p><p>asymptotic: witness, steering, <LaTeX formula="k" />–<LaTeX formula="n" /></p><p>witness cross-checked with pseudo-experiments</p></div>
<div class="rp card" v-click="3"><b>Status</b><p><strong>preliminary</strong>; paper in preparation</p><p>independent analysis of DELPHI open data</p><p>systematic uncertainties included in the fit</p></div>
</div>

<!--
Before the comparison with other experiments, one slide on how to read all this. I would rather say it myself than be asked.

[click] First, what kind of statement is this? It is a statement about the quantum state of the tau pair. We reconstruct the spin density matrix, and we find that this matrix belongs to the class of states that violate the CHSH inequality. It is not a Bell experiment in the sense of Aspect or of the loophole-free tests of 2015. We do not choose measurement settings: the taus decay on their own. And we read the spins from the decay products using the known dynamics of the weak decay, which is itself quantum mechanics. There is a lively discussion in the literature on what collider experiments can say about local realism. I take the conservative position: we determine the state, and the state is Bell-nonlocal.

[click] Second, it is a measurement. The fit does not assume the Standard Model for the fifteen coefficients, and it does not force the answer to be a valid density matrix. Each coefficient is free and has its uncertainty. All fifteen agree with the Standard Model reference within two sigma.

[click] Third, the significances. For the first fixed-axis expression, the mean and the best-axes CHSH, they come from pseudo-experiments. For the witness, for steering and for the second fixed-axis expression, they come from the fit with Gaussian propagation. At fifteen and eight sigma, that is sufficient.

[click] And fourth, the results are preliminary. Like every collider measurement, it relies on the simulation of the detector and of the tau decays. The corresponding uncertainties are in the fit and in the numbers I showed. The paper is in preparation.
-->

<style>
.g4 { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:30px 26px; margin-top:40px; }
.g4 .rp { margin:0; padding:16px 18px 18px; } .g4 .rp > b { font-size:19px; margin-bottom:4px; } .g4 .rp > p { font-size:15px; line-height:1.8; }
</style>
