---
layout: model
clicks: 3
---

# A benchmark first: two neutrinos in top-quark pairs

::subtitle::

<LaTeX formula="t\bar t\to b\ell^+\nu\;\bar b\ell^-\bar\nu" /> · dataset and metric from <a href="https://doi.org/10.1140/epjc/s10052-022-10245-9" style="font-style:italic;color:var(--blue);border-bottom:1px solid color-mix(in srgb, var(--blue) 45%, transparent);text-decoration:none">Eur. Phys. J. C 82 (2022) 285</a>; only the reconstruction is ours

::stage::

<div class="qepage">
<NeutrinoInference :step="$clicks" />
<QePrecision />
</div>

<div class="stats qe">
<div><b>3.33%</b><span>uncertainty on <LaTeX formula="\Delta" />, against <em>5.26%</em> in the published benchmark</span></div>
<div><b>3.88%</b><span>with only <em>1.5%</em> of the training events: 5.58% without pretraining</span></div>
<div><b>5×</b><span>more stable under detector calibration shifts</span></div>
</div>

<style>
.qepage { display:grid; grid-template-columns:1fr 330px; gap:26px; align-items:center; }
.stats { display:grid; grid-template-columns:1fr 1.35fr .9fr; gap:26px; margin-top:13px; padding-top:12px; border-top:1.5px solid var(--model-fg); }
.stats.qe { grid-template-columns:1.15fr 1.15fr .8fr; margin-top:8px; padding-top:10px; }
.stats div { display:flex; align-items:center; gap:12px; }
.stats b { font-size:38px; line-height:1; font-weight:700; letter-spacing:-.04em; color:var(--task-cls); white-space:nowrap; }
.stats.qe b { font-size:34px; }
.stats span { font-size:14.5px; line-height:1.28; color:var(--model-fg); }
</style>

<!--
Before DELPHI, a benchmark where the answer is known, because it is simulation.

This has the same structure as our tau pair: two parents, here two top quarks; neutrinos that escape; and spins that are read from a decay product in the parent's rest frame. To reach that frame we need the neutrinos. What differs: it is fast simulation, there are no detector systematics, and the analyser of the top quark is a clean lepton.

The spin correlations are combined into one number, Delta. If it is greater than zero the pair is entangled. The formula differs from the tau one only because it is a different state; the logic is the same.

[click] First the assignment head decides which jet and which lepton belong to the same top quark.

[click] Then the generative head samples the momenta of the two neutrinos, given everything that was observed.

[click] With the event completed we go to the rest frames and read the spin correlations. The dataset and the metric are those of a published benchmark; we replace the reconstruction. The quantity evaluated is the precision on Delta itself, so the question is tested directly: do the spin correlations survive the inference? They do: 3.3 percent, against 5.3 for the published method. And with 1.5 percent of the training events the pretrained model is at 3.9 percent, where training from scratch gives 5.6.

What carries over to the tau pair is one statement: sampled neutrinos keep the spin-correlation information. This is a benchmark, not a measurement. The tau pair in DELPHI is the measurement.
-->
