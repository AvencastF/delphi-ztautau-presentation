---
layout: model
clicks: 3
---

# <EveNetMark />: a foundation model for collision events

::subtitle::

Learn once what is common to all collisions, then adapt to each analysis · <a href="https://doi.org/10.1038/s42256-026-01322-9" style="font-style:italic;color:var(--blue);text-decoration:none">Nature Machine Intelligence (2026)</a>

::stage::

<div class="cols" style="--cols: 1fr 1fr; gap: 34px; align-items:start; padding-top:26px">
<div>

<v-clicks>

- **Input**: an event as a set of particles
  - energy, direction, charge, type of each one
- **Pretraining**: 500 million simulated LHC collisions
  - ten Standard Model processes
  - supervised and self-supervised tasks together
- **Fine-tuning**: a small sample of the new problem
  - the pretrained weights are the starting point

</v-clicks>

</div>
<div>

## Why it matters for this measurement

- **Limited simulation** of a detector of the 1990s
  - a pretrained model needs less of it: shown next, on a benchmark
- **A generative head**
  - for one event, many possible neutrino solutions
  - a *distribution* of answers, not one answer

</div>
</div>

<!--
What is a foundation model, in our field? The idea is the same as for language models. Instead of training one network from zero for each analysis, one trains a large model once, on a very large and varied sample, to learn what is common. Then one adapts it to each specific problem with a much smaller sample.

[click] For us, the input is a collision event, represented as a set of particles. For each particle: its energy, its direction, its charge, what kind of particle it is. There is no natural order among them, so the architecture treats the event as a set, with attention between particles.

[click] EveNet was pretrained on 500 million simulated LHC collisions from ten Standard Model processes, with several tasks at the same time. Some are supervised: what process is this, which particles come from the same parent. Some are self-supervised: hide part of the event and regenerate it.

[click] Fine-tuning then starts from the pretrained weights and uses a small sample of the new problem.

Why does this matter here? Two reasons. First, simulation of a detector from the 1990s is expensive and limited. A model that has already learned kinematics and decay patterns needs less of it. Second, and more important, EveNet has generative heads. Given the visible particles of one event, it does not return one estimate of the neutrinos. It returns samples from the distribution of neutrino momenta compatible with what was seen. For an under-constrained problem this is the right kind of answer.
-->
