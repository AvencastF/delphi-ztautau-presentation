---
layout: model
clicks: 3
---

# Interpretation and limitations

::stage::

<div class="g4">
<div class="rp card"><b>What is measured</b><p>the spin state of the <LaTeX formula="\tau" /> pair, from the decay distributions</p><p>measurement axes not chosen by the experiment</p><p><strong>not a loophole-free test</strong> of local realism</p></div>
<div class="rp card" v-click="1"><b>Assumptions</b><p>15 coefficients free in the fit; <strong>no SM constraint</strong></p><p><LaTeX formula="\tau" /> decay dynamics (spin analysers) from simulation</p><p>all 15 coefficients within <LaTeX formula="2\sigma" /> of the SM Ref.</p></div>
<div class="rp card" v-click="2"><b>Significances</b><p>pseudo-experiments: <LaTeX formula="|C_{kk}-C_{rr}|" />, mean, optimal CHSH</p><p>from the fit: witness, steering, <LaTeX formula="|C_{kk}+C_{nn}|" /></p><p>witness cross-checked with pseudo-experiments</p></div>
<div class="rp card" v-click="3"><b>Status: preliminary</b><p>detector and decay simulation: uncertainties in the fit</p><p>independent analysis of DELPHI open data</p><p><strong>paper in preparation</strong></p></div>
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
