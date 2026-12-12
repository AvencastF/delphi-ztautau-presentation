---
layout: model
clicks: 2
---

# EveNet in this analysis: two tasks

::stage::

<TwoTasks :step="$clicks" />

<div class="take"><b>Both are trained on simulation only.</b> The neutrino model gets no identification inputs.</div>

<!--
EveNet is fine-tuned twice, for two different tasks, with different inputs and different outputs.

[click] The first task is classification: which decay did each tau take? Electron, muon, pion or rho on each side, so sixteen classes. The classes are charge-ordered: the decay of the tau minus first, then the decay of the tau plus. Pi-rho and rho-pi are different classes. This matters because the measurement separates the two taus: the spin of the tau minus and the spin of the tau plus are different entries of the matrix. This model gets everything the detector knows about each particle: its momentum and charge, the electron and muon identification tags, the calorimeter showers, the impact parameter. And a set of event-level variables, including the photons far from the tracks. The output is one score per class. Events where the best score is below one half are not thrown away: they go to a control sample, which constrains the simulation in the fit.

Some of the identification inputs are not perfectly described by the simulation. The effect is on the rates of the classes, and the fit has free normalisation factors for exactly that.

[click] The second task is generation: where are the neutrinos? This is the diffusion head. Its inputs are deliberately fewer: only the momenta and charges of the particles, the event variables, the impact parameters of the two leading tracks, and the decay class from the first model as a condition. No identification inputs. The output is the direction of each tau, as two angles relative to its leading track. With the tau direction and the tau mass the neutrino follows. We draw sixteen times per event; each draw is a complete event and enters the measurement with weight one sixteenth.

Both models are trained on simulation only, on one half of the simulated sample; the other half builds the templates of the fit. The data are never used to train.
-->

<style>
.take { margin-top:14px; padding:10px 16px; font-size:16px; white-space:nowrap; color:var(--model-fg); background:var(--model-panel); border-left:3px solid var(--model-accent); }
.take b { color:var(--model-accent); }
</style>
