---
layout: model
clicks: 3
---

# Reading a spin from a decay

::subtitle::

The <LaTeX formula="\tau" /> lives <LaTeX formula="3\times10^{-13}" /> s and flies about 2 mm: its decay is the only spin measurement we get

::stage::

<div class="cols top" style="--cols: 1fr 1.25fr; gap: 30px">
<div>

<div class="eq"><LaTeX block formula="\frac{1}{\Gamma}\frac{d\Gamma}{d\cos\theta}=\tfrac12\big(1+\kappa\,P\cos\theta\big)" /></div>

<v-clicks>

- **The weak decay violates parity**
  - the decay products remember the spin direction
- **<LaTeX formula="\kappa" />, the analysing power**: how much they remember
- **Two decays, two directions**
  - their joint distribution gives <LaTeX formula="C_{ij}" />

</v-clicks>

</div>
<div>

| Decay | Fraction | Analysing power |
|---|---|---|
| <LaTeX formula="\tau\to\pi\,\nu" /> | 11% | <span class="win">1</span><small>the pion direction</small> |
| <LaTeX formula="\tau\to\rho\,\nu\to\pi\pi^0\nu" /> | 25% | <span class="win">1</span><small>if the <LaTeX formula="\pi" /> and <LaTeX formula="\pi^0" /> are both used</small> |
| <LaTeX formula="\tau\to e\,\nu\nu,\ \mu\,\nu\nu" /> | 35% | 0.33<small>two neutrinos share the information</small> |

<p class="note">These four decays of each <LaTeX formula="\tau" />: 16 combinations for the pair, all used.<br><b>The catch</b>: <LaTeX formula="\theta" /> is defined in the rest frame of the <LaTeX formula="\tau" />, which we do not know.</p>

</div>
</div>

<!--
How does one measure the spin of a particle that lives for three tenths of a picosecond? One cannot put it in a magnetic field. It flies about two millimetres and decays.

[click] The decay is a weak decay, and the weak interaction violates parity maximally. As a consequence the decay products are not emitted isotropically with respect to the spin. Take the simplest case, tau to a pion and a neutrino. The pion prefers to go along the spin direction for one helicity and against it for the other. So the direction of the pion is a measurement of the spin, one event at a time, with the statistics of a cosine distribution.

[click] The coefficient kappa is called the analysing power. It says how strongly the decay products remember the spin. For the pion it is one, the maximum. For the rho decay, pi pi-zero nu, it is also one, but only if one uses the two pions separately. If one only uses the direction of their sum, it drops to about a half. For the decays to an electron or a muon there are two neutrinos, the information is shared among three particles, and what the charged lepton keeps is a third.

[click] With two taus we get two directions per event. Their joint distribution, the product of two such cosines, measures the correlation matrix C, element by element.

We use these four decays on each side. That is sixteen combinations for the pair, and together they cover about half of all tau pairs.

And here is the catch, at the bottom. The angle theta is defined in the rest frame of the tau. To go to that frame, we need the momentum of the tau. And we do not have it.
-->
