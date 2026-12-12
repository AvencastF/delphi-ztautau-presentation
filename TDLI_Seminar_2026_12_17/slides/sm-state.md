---
layout: model
clicks: 3
---

# What the Standard Model predicts

::subtitle::

At the <LaTeX formula="Z" /> pole the two spins are almost maximally correlated

::stage::

<div class="cols top" style="--cols: 1fr 1.02fr; gap: 36px">
<div>
<SpinMatrix big title="Correlation matrix C · Standard Model reference"
  :c="[[0.77, 0.01, 0.00], [0.01, -0.77, 0.00], [0.00, 0.00, 1.00]]"
  :b="[[0.01, 0.00, 0.14], [0.01, 0.00, 0.14]]" />
<p class="note" style="margin-top:12px">For <LaTeX formula="\tau" /> at large angle to the beam, <LaTeX formula="|\cos\Theta|<0.59" />. Simulated with KKMC, the standard generator for this process.</p>
</div>
<div>

<div class="eq" style="margin-top:22px"><LaTeX block formula="|\psi\rangle\;\simeq\;a\,|\tau^-_L\,\tau^+_R\rangle\;+\;b\,|\tau^-_R\,\tau^+_L\rangle" /></div>

<v-clicks>

- **Along the flight direction**: <LaTeX formula="C_{kk}\simeq 1" />
  - the <LaTeX formula="Z" /> makes a <LaTeX formula="\tau^-" /> and a <LaTeX formula="\tau^+" /> of opposite helicity
- **In the transverse plane**: <LaTeX formula="C_{nn}\simeq -C_{rr}\simeq 0.77" />
  - the interference of the two terms: they add *coherently*
  - a classical mixture would give 0, and no entanglement
- **A small polarisation**: <LaTeX formula="B_k\simeq 0.14" />
  - <LaTeX formula="|a|\neq|b|" />: parity violation in the <LaTeX formula="Z" /> couplings
  - measured precisely at LEP; the correlations were not

</v-clicks>

</div>
</div>

<!--
What do we expect? The Standard Model makes a sharp prediction, and it is a simple one. On the left is the correlation matrix in the axes I just defined. It is almost diagonal.

The structure is easy to understand from the state on the right, written schematically for one beam helicity. The Z has a vector and axial coupling, so it produces a tau minus and a tau plus with opposite helicities. There are two such combinations, left-right and right-left, and the pair is in a superposition of the two.

[click] The element along the flight direction is one. That is just the statement that the helicities are opposite.

[click] The interesting part is transverse. C n n is plus 0.77 and C r r is minus 0.77. These come from the interference between the two terms. If the two combinations were produced as a classical mixture, sometimes one and sometimes the other, these transverse elements would vanish. They do not vanish because the two terms add coherently. That coherence is the entanglement, and the transverse correlations are where it shows.

The value is 0.77 and not 1 because we average over the scattering angle. At ninety degrees to the beam the correlation is maximal; we use events at large angle, where it is strong.

[click] The polarisation is small, about 0.14 along the flight direction. It exists because the two amplitudes are not equal: the Z couples differently to left- and right-handed fermions. That number was measured very precisely at LEP, because it gives the weak mixing angle. The correlations were not.

I call these numbers the Standard Model reference. They come from our simulation, which uses KKMC, the standard generator for this process.

Suppose we could measure this matrix. What would it tell us about the state?
-->
