---
layout: model
clicks: 4
---

# What the Standard Model predicts at the <LaTeX formula="Z" /> pole

::stage::

<div class="cols top" style="--cols: 1.32fr 1fr; gap: 32px">
<SMState :step="$clicks" />
<div>

<v-clicks>

- **The <LaTeX formula="Z" /> has spin 1**: the two <LaTeX formula="\tau" /> spins point the same way along the flight axis
  - two ways: <LaTeX formula="\tau^-_L\tau^+_R" /> or <LaTeX formula="\tau^-_R\tau^+_L" />
  - <i>L</i>, <i>R</i>: spin against, or along, the particle's own motion
  - in both, <LaTeX formula="C_{kk}=+1" />
- **A superposition of <LaTeX formula="\tau^-_L\tau^+_R" /> and <LaTeX formula="\tau^-_R\tau^+_L" />**
  - their interference correlates the spins in the transverse plane: <LaTeX formula="C_{nn}" />, <LaTeX formula="C_{rr}" />
- **How much depends on the angle** to the beam
  - at 90°: the maximally entangled state
  - along the beam: the beam tells which of the two, a classical mixture
- **<LaTeX formula="\tau^-_L\tau^+_R" />: 57% · <LaTeX formula="\tau^-_R\tau^+_L" />: 43%**
  - the difference is the polarisation: <LaTeX formula="B_k=0.57-0.43=0.14" />
  - parity violation in the <LaTeX formula="Z" /> couplings; measured precisely at LEP

</v-clicks>

</div>
</div>

<p class="src">Tree level at the Z pole: <LaTeX formula="C_{nn}=-C_{rr}=\sin^2\Theta/(1+\cos^2\Theta)" />, <LaTeX formula="C_{kk}=1" />, up to a factor <LaTeX formula="C_{TT}\simeq1" /> on the transverse elements</p>

<style>
.cols ul > li { font-size:16.5px; margin-bottom:8px; }
.cols ul ul > li { font-size:14px; }
</style>

<!--
What do we expect? At the Z pole, where the tau pair comes from a real Z boson, the Standard Model makes a sharp prediction. I will give it as a picture.

[click] The Z has spin one. The two taus fly apart back to back, and to carry the spin of the Z their two spins must point the same way along the flight axis. There are two ways to do that: both spins along the axis, or both against it. These are the two helicity combinations, and I label them under the pictures. L, left-handed, means the spin points against the particle's own motion; R, right-handed, along it. In the first picture the tau minus is left-handed and the tau plus right-handed; in the second it is the reverse. Either way, if I measure both spins along the flight direction I always find them equal. That is C k k equal to plus one. It is exactly the pattern of the classical example on the previous slide.

[click] But the pair is not in one configuration or the other. It is in a superposition of the two. That is the whole difference with a classical mixture, and it has a measurable consequence: the two terms interfere, and the interference correlates the spins in the transverse plane as well. Those are the elements C n n and C r r that we will measure.

[click] How much depends on one thing: the angle between the tau and the beam. Watch the three numbers as the angle moves. C k k stays at one. The two transverse elements, C n n and C r r, are equal and opposite, and they follow the angle. At ninety degrees to the beam they reach plus one and minus one: that is the maximally entangled state of the previous slide. Towards the beam direction they fall to zero. The reason is simple: along the beam, the spin of the incoming electron tells which of the two configurations was produced. There is nothing left to interfere, and we are back to a mixture. So what one measures depends on which angles one selects. I will give the numbers for our selection when we come to the results.

[click] Last, the two configurations are not equally likely. Left-right, with the tau minus left-handed, is produced 57 per cent of the time; right-left, 43 per cent. This is parity violation: the Z couples differently to left- and right-handed fermions. The difference between the two, 0.14, is the polarisation of each tau along the flight axis: the coefficient B k of our fifteen. That number was measured very precisely at LEP, because it gives the weak mixing angle. The correlations were not.

Suppose we could measure this matrix. What would it tell us about the state?
-->
