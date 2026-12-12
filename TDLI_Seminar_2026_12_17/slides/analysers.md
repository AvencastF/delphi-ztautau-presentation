---
layout: model
clicks: 6
---

# <LaTeX formula="\tau" /> decays: the spin analyser

::stage::

<div class="cols" style="--cols: 300px minmax(0, 1fr); gap: 22px; height:auto; align-items:center">
<div class="eq" style="margin:0"><LaTeX block formula="\frac{1}{\Gamma}\frac{d\Gamma}{d\cos\theta}=\tfrac12\big(1+\kappa\cos\theta\big)" /></div>
<p class="note" style="margin:0; font-size:14.5px; white-space:nowrap">A <LaTeX formula="\tau" /> with its <b>spin up</b> (arrow), in its rest frame. Each dot is one decay.<br><LaTeX formula="\theta" />: the angle between the spin and the direction used.<br><LaTeX formula="\kappa" />, <b>the analysing power</b>: how much that direction remembers the spin.</p>
</div>

<AnalyserDemo :step="$clicks" style="margin-top:10px" />

<div class="cols top" style="--cols: 1fr 1fr; gap: 30px; height:auto; margin-top:10px">
<div v-click="5">

- **Two decays together give <LaTeX formula="C_{ij}" />**
  - each pair of decays weighs <LaTeX formula="\kappa_+^2\,\kappa_-^2" />

</div>
<div v-click="6">

- **<LaTeX formula="\theta" /> is defined in the <LaTeX formula="\tau" /> rest frame**
  - this needs the <LaTeX formula="\tau" /> direction, which the neutrinos hide

</div>
</div>

<!--
How does one measure the spin of a particle that lives for three tenths of a picosecond? One cannot put it in a magnetic field. It flies about two millimetres and decays. But the decay is a weak decay, and the weak interaction violates parity. So the decay products are not emitted isotropically with respect to the spin. This is the formula: the direction follows one plus kappa times the cosine of the angle to the spin. Kappa is called the analysing power.

Let me show what that means. In each picture the tau sits at the centre, in its rest frame, with its spin pointing up.

[click] The simplest decay: tau to a pion and a neutrino. Each dot is a pion from one decay. They fly preferentially along the spin, and almost never against it. The outline is the distribution. Here kappa is one, the maximum. If I show you where the pions go, you can tell where the spin points.

[click] The most frequent decay is to a rho and a neutrino: a quarter of all tau decays. Suppose we only use the direction of the rho. The rho has spin one, and its own polarisation dilutes the information. Kappa is 0.46. Look at the picture: the pattern is much rounder. The spin is still up, but it is harder to tell. In statistical terms the weight of an event goes as kappa squared, 0.21: one needs almost five times more events for the same precision.

[click] But the information is not lost. It sits in how the rho then decays into a charged pion and a neutral pion. If the two pions are measured separately, one can build a direction that has the full analysing power again: kappa is one. Same decay, same events, five times more information. This is the first place where the reconstruction matters: the neutral pion, two photons in the calorimeter, has to be found. Keep this picture; it comes back when I show where our precision comes from.

[click] For the decays to an electron or a muon there are two neutrinos. The information is shared among three particles, and what the charged lepton keeps is a third. These decays are a third of all taus, but they carry little spin information.

[click] With two taus we get two directions per event. Their joint distribution, the product of two such cosines, measures the correlation matrix C, element by element. And the weights multiply: a pair of decays counts with the product of the two kappa squared. Two rho decays read by their directions alone are worth four per cent of two fully analysed ones.

We use these four decays on each side. That is sixteen combinations for the pair.

[click] And here is the catch. Everything I have drawn is in the rest frame of the tau. To go to that frame we need the momentum of the tau. And we do not have it.
-->
