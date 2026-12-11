---
layout: model
clicks: 2
---

# What the Standard Model predicts

::subtitle::

At the <LaTeX formula="Z" /> pole the two spins are almost maximally correlated

::stage::

<div class="cols top" style="--cols: 1fr 1.05fr; gap: 34px">
<SpinMatrix title="Correlation matrix C · Standard Model reference"
  :c="[[0.77, 0.01, 0.00], [0.01, -0.77, 0.00], [0.00, 0.00, 1.00]]"
  :b="[[0.01, 0.00, 0.14], [0.01, 0.00, 0.14]]" />
<div>

<v-clicks>

- **Along the flight direction**: <LaTeX formula="C_{kk}\simeq 1" />
  - the <LaTeX formula="Z" /> couples to a <LaTeX formula="\tau^-" /> and a <LaTeX formula="\tau^+" /> of opposite helicity
  - the two helicity combinations are produced *coherently*
- **In the transverse plane**: <LaTeX formula="C_{nn}\simeq -C_{rr}\simeq 0.77" />
  - this is the interference between the two helicity combinations
  - without it: a classical mixture, no entanglement

</v-clicks>

<p class="note" v-click="2"><b>Small polarisation</b>, <LaTeX formula="B_k\simeq 0.14" />: parity violation in the <LaTeX formula="Z" /> couplings, measured precisely at LEP.<br>Events with the <LaTeX formula="\tau" /> at large angle to the beam, <LaTeX formula="|\cos\Theta|<0.59" />, simulated with KKMC.</p>

</div>
</div>

<!--
What do we expect? The Standard Model makes a sharp prediction, and it is a simple one. This is the correlation matrix in the axes I just defined. It is almost diagonal.

[click] The element along the flight direction is one. That is angular momentum conservation with a vector coupling: the Z produces a tau minus and a tau plus with opposite helicities. There are two such combinations, left-right and right-left.

[click] The interesting part is transverse. C n n is plus 0.77 and C r r is minus 0.77. These come from the interference between the two helicity combinations. If the two combinations were produced as a classical mixture, half of the time one and half of the time the other, these transverse elements would vanish. They do not vanish because the pair is in a coherent superposition. That coherence is the entanglement, and the transverse correlations are where it shows.

The value is 0.77 and not 1 because we average over the scattering angle. At ninety degrees to the beam the correlation is maximal; we use events at large angle, where it is strong.

The polarisation is small, about 0.14 along the flight direction. It exists because the Z couples differently to left- and right-handed fermions. That number was measured very precisely at LEP, because it gives the weak mixing angle. The correlations were not.

I call these numbers the Standard Model reference. They come from our simulation, which uses KKMC, the standard generator for this process.
-->
