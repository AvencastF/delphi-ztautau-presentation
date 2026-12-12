---
layout: model
---

# What limits the measurement

::subtitle::

Systematic uncertainty in units of the statistical one · observed fit, 28 sources and simulation statistics

::stage::

<div class="cols top" style="--cols: 1.25fr 1fr; gap: 34px">
<div>

| Source | <LaTeX formula="C_{TT}" /> | Witness | Best-axes CHSH |
|---|---|---|---|
| Size of the simulated sample | <span class="num">0.15</span> | <span class="num">0.15</span> | <span class="num">0.15</span> |
| <LaTeX formula="\tau" /> decay modelling | <span class="num">0.14</span> | <span class="num">0.19</span> | <span class="num">0.18</span> |
| Migration between decay classes | <span class="num">0.06</span> | <span class="num">0.07</span> | <span class="num">0.06</span> |
| Detector calibration | <span class="num">0.05</span> | <span class="num">0.07</span> | <span class="num">0.06</span> |
| Particle identification | <span class="num">0.02</span> | <span class="num">0.04</span> | <span class="num">0.05</span> |
| External inputs from the literature | <span class="num">0.05</span> | <span class="num">0.04</span> | <span class="num">0.02</span> |
| Backgrounds, branching fractions | <span class="num">0.01</span> | <span class="num">0.02</span> | <span class="num">0.02</span> |
| **All systematic** | <span class="win">0.22</span> | <span class="win">0.27</span> | <span class="win">0.25</span> |

</div>
<div>

- **Statistics dominate**: systematic about a quarter of statistical
  - total uncertainty larger by 2–4% only
- **Largest physics source**: how the <LaTeX formula="\tau" /> decays to three pions are modelled
  - they leak into the <LaTeX formula="\rho" /> class
- **More data would help directly**
  - a future <LaTeX formula="Z" /> factory: about <LaTeX formula="10^{5}" /> times more <LaTeX formula="Z" /> bosons

</div>
</div>

<style>
td:first-child { font-weight:500 !important; color:var(--model-fg) !important; font-size:16px !important; }
tr:nth-child(1) td:first-child, tr:nth-child(2) td:first-child, tr:last-child td:first-child { font-weight:700 !important; color:var(--model-accent) !important; }
</style>

<!--
What limits the measurement? This table gives the systematic uncertainties in units of the statistical uncertainty, for three of the results.

The total systematic uncertainty is about a quarter of the statistical one. Added in quadrature, it increases the total uncertainty by two to four per cent. This measurement is limited by the number of Z bosons that LEP produced in the 1990s, and by nothing else.

The two largest entries are the finite size of our simulated sample, which we could reduce by generating more, and the modelling of tau decays. The latter is mostly about the decay of the tau to three pions through the a-one resonance. When two of the pions are neutral and not all photons are found, it looks like a rho decay, and its spin dependence is different.

Detector calibration and particle identification, the part of the work that took the longest, end up below a tenth of the statistical uncertainty.

So more data would help directly. I will come back to that at the end.
-->
