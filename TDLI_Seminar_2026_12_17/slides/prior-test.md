---
layout: model
clicks: 3
---

# Validation: neutrino model trained without spin

::stage::

<p class="q"><b>Question</b>Does a neutrino model trained on Standard Model simulation bias the result towards the Standard Model?</p>

<div class="proc">
<div class="p"><i>Classifier</i><b>nominal</b><p>trained on KKMC, unchanged</p></div>
<span>→</span>
<div class="p hot"><i>Neutrino model</i><b>retrained on each sample</b><p>same recipe; the only change</p></div>
<span>→</span>
<div class="p"><i>Applied to</i><b>the nominal KKMC sample</b><p>templates and fit unchanged</p></div>
</div>

<SpinPriorTest :step="$clicks" />

<div class="exp" v-click="3">
<div class="k"><i>If the model carried the spin state of its training sample</i><b>the spin-off model would lose sensitivity</b><p>larger expected uncertainties in the third row</p></div>
<div class="k ok"><i>Result</i><b>the same expected precision</b><p>all 15 coefficients within 0.001; witness <LaTeX formula="15.6\sigma" /> and <LaTeX formula="15.7\sigma" /></p></div>
</div>

<!--
The first validation. The neutrino model is trained on simulation with Standard Model spin correlations. Could it have learned those correlations, and return them whatever the data contain?

First, what is done. Only one thing is changed: the training sample of the neutrino model. The classifier is the nominal one. The retrained neutrino model is applied to the nominal KKMC sample, and the templates and the fit are the nominal ones. So any difference comes from what the neutrino model learned in training.

[click] There are three trainings, with the same recipe. KKMC is the nominal. Pythia 8 with Standard Model spin correlations is a control: it has the same spin state from a different generator, so it tells us how much a change of generator alone does. And Pythia 8 with the spin correlations switched off is the test: in that sample all fifteen coefficients, the polarisations and the correlations, are zero. A model trained on it has never seen a spin effect.

[click] The expected uncertainties of the fit, for the three diagonal correlations. They are the same in the three rows.

[click] What would a bias look like? In a fit to simulation the central values come back at the reference by construction, so the test is in the uncertainties. If the model had taken its spin information from the training sample, the model trained without spin would carry less information, and its uncertainties would be larger. They are not: all fifteen coefficients agree within 0.001, and the significance of the entanglement witness is 15.6 standard deviations against 15.7. The sensitivity comes from the event itself, its kinematics and decay lengths.

The test on central values is the injection test on the next slide.
-->

<style>
.q { margin:0 0 12px; padding:8px 16px; font-size:16.5px; white-space:nowrap; color:var(--ink); background:color-mix(in srgb, var(--model-accent) 9%, transparent); border-left:3px solid var(--model-accent); }
.q b { margin-right:12px; font-size:11.5px; letter-spacing:.07em; text-transform:uppercase; color:var(--model-accent); }
.proc { display:grid; grid-template-columns:minmax(0, .9fr) 20px minmax(0, 1.1fr) 20px minmax(0, 1fr); align-items:center; column-gap:6px; margin-bottom:14px; }
.proc > span { font-size:20px; color:var(--model-muted); text-align:center; }
.proc .p { min-width:0; overflow:hidden; padding:7px 14px 8px; border-radius:8px; background:var(--model-panel); border-top:3px solid var(--model-muted); }
.proc .p.hot { border-top-color:var(--model-accent); }
.proc i, .exp i { display:block; font-style:normal; font-size:11px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; color:var(--model-muted); white-space:nowrap; }
.proc b { display:block; font-size:15.5px; color:var(--ink); white-space:nowrap; } .proc .hot b { color:var(--model-accent); }
.proc p, .exp p { margin:1px 0 0; font-size:12.6px; color:var(--model-fg); white-space:nowrap; }
.exp { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:14px; margin-top:16px; }
.exp .k { min-width:0; overflow:hidden; padding:9px 14px 10px; background:var(--model-panel); border-left:3px solid var(--model-muted); }
.exp .k.ok { border-left-color:var(--model-accent); }
.exp b { display:block; margin-top:1px; font-size:16.5px; color:var(--ink); white-space:nowrap; } .exp .ok b { color:var(--model-accent); }
</style>
