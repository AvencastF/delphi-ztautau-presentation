---
layout: model
clicks: 3
---

# What the Standard Model predicts

::stage::

<div class="cols top" style="--cols: 1fr 1.05fr; gap: 36px">
<div>

<div class="eq" style="margin-top:4px"><LaTeX block formula="|\psi\rangle\;\simeq\;a\,|\tau^-_L\,\tau^+_R\rangle\;+\;b\,|\tau^-_R\,\tau^+_L\rangle" /></div>

<div class="eq"><LaTeX block formula="C(\Theta)\;\simeq\;\begin{pmatrix} +D(\Theta) & 0 & 0\\ 0 & -D(\Theta) & 0\\ 0 & 0 & 1\end{pmatrix},\qquad D=\frac{\sin^2\Theta}{1+\cos^2\Theta}" /></div>

<AngleFactor />

<p class="note" style="margin-top:2px">Rows and columns: <i>n</i>, <i>r</i>, <i>k</i>. Tree level at the <LaTeX formula="Z" /> pole; the transverse elements carry a factor <LaTeX formula="C_{TT}=(|a_\tau|^2-|v_\tau|^2)/(|a_\tau|^2+|v_\tau|^2)\simeq 1" />.</p>

</div>
<div>

<v-clicks>

- **Along the flight direction**: <LaTeX formula="C_{kk}\simeq 1" />
  - the <LaTeX formula="Z" /> makes a <LaTeX formula="\tau^-" /> and a <LaTeX formula="\tau^+" /> of opposite helicity
  - alone, this would be a classical correlation
- **In the transverse plane**: <LaTeX formula="C_{nn}\simeq -C_{rr}\simeq D(\Theta)" />
  - the interference of the two terms: they add *coherently*
  - a classical mixture would give 0, and no entanglement
  - largest at 90° to the beam, zero along it
- **A small polarisation**: <LaTeX formula="|B_k|\simeq 0.14" />
  - <LaTeX formula="|a|\neq|b|" />: parity violation in the <LaTeX formula="Z" /> couplings
  - measured precisely at LEP; the correlations were not

</v-clicks>

</div>
</div>

<!--
What do we expect? The Standard Model makes a sharp prediction, and it is a simple one.

Start from the state, written schematically for one beam helicity. The Z has a vector and an axial coupling, so it produces a tau minus and a tau plus with opposite helicities. There are two such combinations, left-right and right-left, and the pair is in a superposition of the two.

Below it is the correlation matrix that follows, in the axes I just defined. It is diagonal, and it depends on one thing: the angle Theta between the tau and the beam.

[click] The element along the flight direction is one, at any angle. That is just the statement that the helicities are opposite. By itself this is the classical pattern of the previous slide.

[click] The interesting part is transverse. C n n and C r r are equal and opposite, and their size is this function D of the scattering angle. They come from the interference between the two terms of the state. If the two combinations were produced as a classical mixture, sometimes one and sometimes the other, the transverse elements would vanish. They do not vanish because the two terms add coherently. That coherence is the entanglement, and the transverse correlations are where it shows. The curve shows D: it is one at ninety degrees to the beam, where the state is a maximally entangled Bell state, and it falls to zero along the beam. So what one measures depends on which angles one selects. I will give the numbers for our selection when we come to the results.

[click] The polarisation is small, about 0.14 along the flight direction. It exists because the two amplitudes are not equal: the Z couples differently to left- and right-handed fermions. That number was measured very precisely at LEP, because it gives the weak mixing angle. The correlations were not.

Suppose we could measure this matrix. What would it tell us about the state?
-->
