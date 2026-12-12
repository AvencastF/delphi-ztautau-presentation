---
layout: model
clicks: 4
---

# Spin correlation

::stage::

<p class="lead">The two decay angles, measured against axes <LaTeX formula="i" /> and <LaTeX formula="j" />, are distributed as:</p>

<div class="eq big"><LaTeX block formula="\frac{1}{\sigma}\frac{d^2\sigma}{d\cos\theta^+_i\,d\cos\theta^-_j}=\frac14\Big(1+\underbrace{\textcolor{#8c3b4a}{\kappa_+B^+_i\cos\theta^+_i+\kappa_-B^-_j\cos\theta^-_j}}_{\textsf{polarisation}}+\underbrace{\textcolor{#2f6db0}{\kappa_+\kappa_-\,C_{ij}\cos\theta^+_i\cos\theta^-_j}}_{\textsf{spin correlation}}\Big)" /></div>

<div class="cols top" style="--cols: 1fr 1fr; gap: 34px; height:auto">
<div>

<v-clicks>

- **Averages over many events give the coefficients**
  - <LaTeX formula="B_i=3\,\langle\cos\theta_i\rangle/\kappa" />
  - <LaTeX formula="C_{ij}=9\,\langle\cos\theta^+_i\cos\theta^-_j\rangle/(\kappa_+\kappa_-)" />
- **Three axes for each <LaTeX formula="\tau" />**
  - 3 + 3 polarisations, 9 correlations: 15 numbers

</v-clicks>

</div>
<div>

<div v-click="3">

- **What a correlation counts**

<div class="eq count"><LaTeX block formula="C_{ii}=\frac{N(\uparrow\uparrow)+N(\downarrow\downarrow)-N(\uparrow\downarrow)-N(\downarrow\uparrow)}{N(\uparrow\uparrow)+N(\downarrow\downarrow)+N(\uparrow\downarrow)+N(\downarrow\uparrow)}" /></div>

</div>
<div v-click="4">

- **A weak decay analyser costs statistics**
  - the signal scales with <LaTeX formula="\kappa_+\kappa_-" />: 1 for <LaTeX formula="\pi\pi" />, 0.11 for <LaTeX formula="\ell\ell" />

</div>
</div>
</div>

<!--
Now take both taus. For each one we have a decay angle, measured against some axis in its rest frame. The two angles together are distributed like this.

The constant term is what one would see with no spin effect at all. The terms in red are linear in one angle: they measure the polarisation of each tau, B plus and B minus. The term in blue contains both angles: it measures the correlation between the two spins, C. Each term comes with the analysing power kappa of the decay, from the previous slide.

[click] So the coefficients are averages over many events. The polarisation is three times the mean cosine, divided by kappa. The correlation is nine times the mean product of the two cosines, divided by the two kappas.

[click] There are three axes for each tau. That gives three plus three polarisations and nine correlations: fifteen numbers.

[click] What does a correlation mean? Along a given axis, count the pairs with both spins up or both down, subtract the pairs with opposite spins, and divide by the total. Plus one means always equal, minus one always opposite, zero unrelated.

[click] One practical remark. The correlation term is multiplied by both analysing powers. For two pion decays the product is one; for two leptonic decays it is one ninth. A weak analyser costs statistics, and this is why the choice of the analyser matters later in the talk.

These fifteen numbers have a name.
-->

<style>
.lead { margin:6px 0 8px; font-size:18.5px; color:var(--model-fg); }
.eq.big { font-size:20px !important; padding:14px 14px 8px !important; margin-bottom:26px !important; }
.eq.count { font-size:16px !important; padding:12px 14px !important; margin:6px 0 18px 22px !important; }
.cols ul > li { font-size:19.5px; margin-bottom:14px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:16.5px; line-height:1.9; margin-bottom:0; white-space:nowrap; }
</style>
