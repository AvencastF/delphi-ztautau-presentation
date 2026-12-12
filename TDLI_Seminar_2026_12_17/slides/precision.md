---
layout: model
clicks: 3
---

# The gain in precision

::subtitle::

The same events, analysed in four ways

::stage::

<div class="cols top" style="--cols: 1.75fr 1fr; gap: 30px">
<Ladder :max="0.16" :step="$clicks" :rows="[
  { name: 'Classical reconstruction', sub: 'τ axis from the visible particles, ρ direction only', v: 0.137, txt: '0.137', z: '–', tone: 'old' },
  { name: '+ full ρ analyser', sub: 'the π and the π⁰ used separately', v: 0.071, txt: '0.071', z: '3.1σ', tone: 'old' },
  { name: '+ neutrinos from EveNet', sub: 'one sampled solution per event', v: 0.056, txt: '0.056', z: '4.2σ', tone: 'new' },
  { name: '+ 16 sampled solutions', sub: 'the nominal analysis', v: 0.047, txt: '0.047', z: '4.9σ', tone: 'new' },
]" />
<div>

- **Information**, <LaTeX formula="1/\sigma^2" />: a factor 8.4 in total
  - as if the data sample were 8 times larger
- **From the neutrino reconstruction**: a factor 2.2
  - from 0.071 to 0.047
- **Expected CHSH significance**: from about <LaTeX formula="3\sigma" /> to about <LaTeX formula="5\sigma" />
  - Gaussian estimate, statistical only
  - full treatment: expected <LaTeX formula="4.5\sigma" />, observed <LaTeX formula="5.2\sigma" />

<p class="note">Bars: expected statistical uncertainty on <LaTeX formula="C_{TT}" />. Right column of the chart: expected significance of the best-axes CHSH. Expected values, statistical uncertainty only; the steps depend on their order.</p>

</div>
</div>

<!--
How much of this is the model, and how much is everything else? We answered this on the same events, by switching the ingredients on one at a time. These are expected uncertainties on C T T, statistical only.

Start with a classical analysis. Take the tau direction from the visible particles alone, and for the rho decay use only the direction of the rho. The uncertainty is 0.137. This row is our own approximation of a reconstruction of the 1990s, not DELPHI's code.

[click] Use the full rho analyser, the charged and the neutral pion separately. The uncertainty halves, to 0.071. This is physics that was known in the 1990s; it needs good photon reconstruction.

[click] Now replace the classical tau direction by the neutrinos from EveNet, taking one sample per event: 0.056.

[click] And use sixteen samples per event: 0.047. This is the nominal analysis. Sixteen draws do not add events. They average out the randomness of a single draw, so each event contributes its whole distribution of possible angles instead of one random point of it.

In terms of information, one over sigma squared, the total gain is a factor 8.4. It is as if the data sample had been made eight times larger. The share of the model, the last two steps, is a factor 2.2.

And look at the right column: the expected significance of the CHSH test. Without the model it is about three sigma. With it, about five. These are Gaussian estimates with statistical uncertainties only; with the full treatment the expected significance is 4.5, and we observe 5.2.

One caveat on reading the chart: the steps are not independent factors. Better tau kinematics make the rho analyser more useful, and the other way round. So the split depends on the order.
-->
