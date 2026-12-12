---
layout: model
clicks: 4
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
- **The catch**: <LaTeX formula="\theta" /> lives in the <LaTeX formula="\tau" /> rest frame
  - and we do not know where the <LaTeX formula="\tau" /> went

</v-clicks>

</div>
<div>

| Decay | Fraction | Analysing power |
|---|---|---|
| <LaTeX formula="\tau\to\pi\,\nu" /> | 11% | <span class="win">1</span><small>the pion direction</small> |
| <LaTeX formula="\tau\to\rho\,\nu\to\pi\pi^0\nu" /> | 25% | 0.46 <span class="to">→</span> <span class="win">1</span><small>0.46 with the <LaTeX formula="\rho" /> direction alone; <b>1 if the <LaTeX formula="\pi" /> and the <LaTeX formula="\pi^0" /> are measured separately</b></small> |
| <LaTeX formula="\tau\to e\,\nu\nu,\ \mu\,\nu\nu" /> | 35% | 0.33<small>two neutrinos share the information</small> |

<p class="note"><b>The <LaTeX formula="\rho" /> problem</b>: the most frequent decay loses half of its analysing power unless the <LaTeX formula="\pi^0" /> is reconstructed.<br>These four decays of each <LaTeX formula="\tau" />: 16 combinations for the pair, all used.</p>

</div>
</div>

<style>
.to { color:var(--model-muted); margin:0 4px; }
td:nth-child(3) { font-size:19px !important; }
td:nth-child(3) .win { font-size:24px !important; }
td:nth-child(3) small { font-size:13px !important; }
td small b { color:var(--task-cls); font-weight:650; }
</style>

<!--
How does one measure the spin of a particle that lives for three tenths of a picosecond? One cannot put it in a magnetic field. It flies about two millimetres and decays.

[click] The decay is a weak decay, and the weak interaction violates parity maximally. As a consequence the decay products are not emitted isotropically with respect to the spin. Take the simplest case, tau to a pion and a neutrino. The pion prefers to go along the spin direction for one helicity and against it for the other. So the direction of the pion is a measurement of the spin, one event at a time, with the statistics of a cosine distribution.

[click] The coefficient kappa is called the analysing power. It says how strongly the decay products remember the spin. For the pion it is one, the maximum. The rho decay is the most frequent one, a quarter of all tau decays, and it has a problem. The rho has spin one, and its own polarisation dilutes the information: if one only uses the direction of the rho, the analysing power is 0.46. The information is not lost, though. It sits in how the rho decays into a charged pion and a neutral pion. If the two pions are measured separately, the analysing power goes back to one. So the rho is worth as much as the pion, provided the neutral pion is reconstructed. For the decays to an electron or a muon there are two neutrinos, the information is shared among three particles, and what the charged lepton keeps is a third.

[click] With two taus we get two directions per event. Their joint distribution, the product of two such cosines, measures the correlation matrix C, element by element.

We use these four decays on each side. That is sixteen combinations for the pair, and together they cover about half of all tau pairs.

[click] And here is the catch. The angle theta is defined in the rest frame of the tau. To go to that frame, we need the momentum of the tau. And we do not have it.
-->
