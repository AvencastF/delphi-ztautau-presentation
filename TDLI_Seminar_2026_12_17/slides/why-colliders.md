---
layout: model
clicks: 1
---

# Quantum correlations: table-top and collider

::stage::

<div class="vs">
<span></span><h4>Table-top Bell test</h4><h4 class="hep">Collider</h4>

<b>System</b>
<p>photons, atoms, spins in solids</p>
<p>pairs of unstable particles: <LaTeX formula="t\bar t,\ \Lambda\bar\Lambda,\ \tau^+\tau^-" /></p>

<b>Energy</b>
<p>eV</p>
<p>GeV to TeV: <LaTeX formula="10^{9}" /> to <LaTeX formula="10^{12}" /> eV</p>

<b>Measurement</b>
<p>a setting chosen by the experimenter, for each pair</p>
<p><em>no setting to choose</em>: the particle decays, and the decay direction follows the spin</p>

<b>What is recorded</b>
<p>one outcome, ±1, on each side</p>
<p>momenta of the decay products; from many events, the <em>spin density matrix</em></p>

<b>What is concluded</b>
<p>local hidden variables excluded, loophole-free since 2015</p>
<p>which state was produced: entangled, steerable, Bell-nonlocal. <em>Quantum mechanics is assumed for the decay</em></p>
</div>

<p class="take" v-click="1">At a collider one measures <b>the state</b>, then asks what kind of state it is. It is not a test of local realism.</p>

<div class="src">Loophole-free: <a href="https://doi.org/10.1038/nature15759">Hensen et al., Nature 526 (2015) 682</a> · on Bell tests with decays: <a href="https://doi.org/10.1016/0370-2693(92)90071-B">Abel, Dittmar, Dreiner, PLB 280 (1992) 304</a>; <a href="https://doi.org/10.1007/JHEP08(2026)067">Abel et al., JHEP 08 (2026) 067</a>; <a href="https://doi.org/10.1140/epjc/s10052-026-16099-9">Aguilar-Saavedra et al., EPJC 86 (2026) 868</a></div>

<style>
.vs { display:grid; grid-template-columns:150px 1fr 1.25fr; column-gap:22px; align-items:baseline; margin-top:2px; }
.vs h4 { margin:0; padding:0 0 7px; font-size:13px; font-weight:700; letter-spacing:.08em; text-transform:uppercase; color:var(--model-muted); border-bottom:2px solid var(--model-muted); }
.vs h4.hep { color:var(--model-accent); border-bottom-color:var(--model-accent); }
.vs > b, .vs > p { margin:0; padding:10px 0 10px; border-bottom:1px solid var(--model-line); align-self:stretch; }
.vs > b { font-size:14.5px; font-weight:700; color:var(--model-fg); }
.vs > p { font-size:16.5px; line-height:1.3; color:var(--model-fg); }
.vs > p em { font-style:normal; font-weight:650; color:var(--model-accent); }
.take { margin:16px 0 0; padding:10px 16px; font-size:17.5px; line-height:1.35; color:var(--model-fg); background:var(--model-panel); border-left:3px solid var(--model-accent); }
.take b { color:var(--model-accent); }
</style>

<!--
Before the state itself, two minutes on why anyone would ask this question at a collider, and on what is different there. Compare the two worlds, line by line.

The system. On the table: photons, atoms, spins in solids, at energies of electron-volts. At a collider: pairs of unstable particles, top quarks, hyperons, tau leptons, at energies nine to twelve orders of magnitude higher.

The measurement. This is the line that matters. In a Bell test the experimenter chooses a setting, a polariser angle, freely and for each pair. At a collider there is no setting to choose. The particle decays by itself, and the direction of its decay products follows, statistically, the direction of its spin. The decay is the measurement.

What is recorded. On the table, one outcome, plus or minus one, on each side. At a collider, the momenta of the decay products, and from many events one reconstructs the spin density matrix.

What is concluded. On the table, local hidden-variable models are excluded, and since 2015 without loopholes. At a collider the conclusion is about which state was produced: whether it is entangled, steerable, Bell-nonlocal. To read the spin from the decay we assume quantum mechanics for the decay itself. This point was made for exactly our process, Z to tau tau, already in 1992, and again this year.

[click] So, to be clear from the start: at a collider one measures the state, and then asks what kind of state it is. It is not a test of local realism. I will come back to this when I show the results.
-->
