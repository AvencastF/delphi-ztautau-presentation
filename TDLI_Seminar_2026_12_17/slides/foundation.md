---
layout: model
clicks: 2
---

# <EveNetMark />: a foundation model

<MyPaper j="Nat. Mach. Intell. 8 (2026) 1682" r="project lead" href="https://doi.org/10.1038/s42256-026-01322-9" />

::stage::

<div class="three">
<div class="c a"><i>Pretrained at the LHC</i><b>500 million</b><p>simulated pp collisions at 13 TeV</p><p>one model, five kinds of task</p></div>
<div class="c b"><i>Here: a transfer test</i><b>LHC → LEP</b><p>another collider and energy: <LaTeX formula="e^+e^-" />, 91 GeV</p><p>simulation is unlimited here: a clean test</p></div>
<div class="c g"><i>Generative heads</i><b>Diffusion</b><p>generates what the detector did not see</p><p>here: the neutrinos of the two <LaTeX formula="\tau" /> decays</p></div>
</div>

<div class="arch"><EveNetArchitecture scene="core" :step="Math.min($clicks, 1)" /><span class="use u1" v-click="2">used here: decays</span><span class="use u2" v-click="2">used here: neutrinos</span></div>

<!--
Now the model. EveNet is a foundation model for collision events. It is my paper, published this year in Nature Machine Intelligence; I led the project.

The idea is the same as for language models. Instead of training one network from zero for each analysis, one trains a large model once, on a very large and varied sample, and then adapts it to each problem. EveNet was pretrained on 500 million simulated LHC collisions. The input is an event as a set of particles; the output can be five kinds of answers.

[click] Inside: shared stages put each particle in the context of the whole event, and several heads read that context. Three are discriminative: classification, assignment, segmentation. Two are generative, diffusion decoders. 

[click] Two of these heads are used in this analysis: the classification head for the decays, and the supervised generation head for the neutrinos.

Two things matter for today. First, this measurement is a real test of transfer. The model was pretrained on proton collisions at 13 TeV and is used here on electron-positron collisions at 91 GeV, in a different detector. And the usual argument for pretraining, that simulation is scarce, does not apply: we run the DELPHI simulation ourselves and can produce as much as we want. So the question is clean: does pretraining at the LHC still help at LEP?

Second, the diffusion head. Given the visible particles, it generates the particles that were not seen. For us, the neutrinos.
-->

<style>
.three { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:14px; }
.three .c { padding:9px 14px 10px; border-radius:8px; background:var(--model-panel); border-top:3px solid var(--task-cls); }
.three .c.b { border-top-color:var(--model-accent); } .three .c.g { border-top-color:var(--task-seg); }
.three i { display:block; font-style:normal; font-size:11.5px; font-weight:700; letter-spacing:.06em; text-transform:uppercase; color:var(--model-muted); }
.three b { display:block; margin:2px 0 4px; font-size:27px; line-height:1.1; font-weight:700; letter-spacing:-.03em; color:var(--task-cls); white-space:nowrap; }
.three .b b { color:var(--model-accent); } .three .g b { color:var(--task-seg); }
.three p { margin:0; font-size:12.6px; line-height:1.5; color:var(--model-fg); white-space:nowrap; }
.arch { position:relative; width:690px; margin:10px auto 0; }
.use { position:absolute; left:95.5%; transform:translateY(-50%); padding:2px 9px; border-radius:6px; font-size:12.5px; font-weight:700; white-space:nowrap; color:#fff; background:var(--task-cls); }
.use.u1 { top:16.5%; } .use.u2 { top:73.4%; background:var(--model-accent); }
</style>
