---
layout: model
clicks: 3
---

# Result: Bell nonlocality, CHSH <span class="prelim">preliminary</span>

::stage::

<div class="cols top" style="--cols: minmax(0, 1.5fr) minmax(0, 1fr); gap: 26px">
<div>

## Fixed axes · local bound <LaTeX formula="\sqrt2" />

<Tracks :lo="1.0" :hi="2.1" :bound="1.4142" :ticks="[1.2, 1.6, 1.8, 2.0]" bound-label="√2" label-width="168px" value-width="104px" sig-width="96px" :step="$clicks"
  :refs="[1.765, 1.767, 1.537, 1.766]"
  :rows="[
    { f: '|C_{kk}-C_{rr}|', v: 1.751, e: 0.081, txt: '1.75 ± 0.08', sig: '4.1σ', cap: '10⁷ toys' },
    { f: '|C_{kk}+C_{nn}|', v: 1.793, e: 0.076, txt: '1.79 ± 0.08', sig: '5.0σ', cap: 'from the fit' },
    { f: '|C_{nn}-C_{rr}|', v: 1.421, e: 0.080, txt: '1.42 ± 0.08', sig: '–', cap: 'no test', tone: 'plain' },
    { f: '|C_{kk}+\\tfrac12(C_{nn}-C_{rr})|', v: 1.772, e: 0.069, txt: '1.77 ± 0.07', sig: '5.1σ', cap: '2×10⁷ toys', on: 1 },
  ]" />

<div v-click="2">

## Best axes · local bound 2

<Tracks :lo="1.4" :hi="3.0" :bound="2" :ticks="[1.6, 2.4, 2.8]" bound-label="2" label-width="168px" value-width="104px" sig-width="96px"
  :refs="[2.520]"
  :rows="[{ f: '2\\sqrt{m_1+m_2}', sub: 'optimal CHSH', v: 2.643, e: 0.113, txt: '2.64 ± 0.11', sig: '5.2σ', cap: '5×10⁷ toys' }]" />

</div>

<p class="rline">Shaded: local states · grey tick: SM Ref. · toys: pseudo-experiments</p>

</div>
<div>
<div class="rp"><b>CHSH with fixed measurement axes</b><p>axes in the <LaTeX formula="k" />–<LaTeX formula="r" />, <LaTeX formula="k" />–<LaTeX formula="n" /> and <LaTeX formula="n" />–<LaTeX formula="r" /> planes</p><p>linear in <LaTeX formula="C_{ij}" />: <strong>no optimisation bias</strong></p><p><LaTeX formula="k" />–<LaTeX formula="r" />: <strong>Obs. <LaTeX formula="4.1\sigma" /></strong>; <LaTeX formula="k" />–<LaTeX formula="n" />: <strong>Obs. <LaTeX formula="5.0\sigma" /></strong></p><p><LaTeX formula="n" />–<LaTeX formula="r" />: compatible with the bound (SM Ref. 1.54)</p></div>
<div class="rp" v-click="1"><b>Combination of <LaTeX formula="k" />–<LaTeX formula="r" /> and <LaTeX formula="k" />–<LaTeX formula="n" /></b><p>three diagonal elements; smaller uncertainty</p><p><strong>Obs. <LaTeX formula="5.1\sigma" /></strong> (Exp. <LaTeX formula="5.0\sigma" />)</p></div>
<div class="rp" v-click="2"><b>Optimal CHSH (Horodecki)</b><p>axes maximising the violation for the measured <LaTeX formula="C" /></p><p><strong>Obs. <LaTeX formula="5.2\sigma" /></strong> (Exp. <LaTeX formula="4.5\sigma" />)</p></div>
<div class="rp card" v-click="3"><b>CHSH violation in <LaTeX formula="\tau^+\tau^-" /></b><p><strong>Obs. <LaTeX formula="4.1\sigma" /> to <LaTeX formula="5.2\sigma" /></strong>, depending on the expression</p><p><strong>first in a lepton pair</strong></p></div>
</div>
</div>

<!--
Now the strongest property. The CHSH combination involves four correlations, between two measurement axes on each side. For a state with a diagonal correlation matrix like ours, natural choices of axes give simple expressions.

Take the axes in the k-r plane. CHSH exceeds two when the absolute value of C k k minus C r r exceeds the square root of two. We measure 1.75. The significance, from ten million pseudo-experiments, is 4.1 sigma.

Take the k-n plane instead: C k k plus C n n. We measure 1.79, five sigma from the fit.

The third pair, n-r, is not expected to show a violation: the Standard Model value is 1.54, barely above the bound, and we measure 1.42. It is shown for completeness and we make no test of it.

[click] The two useful expressions share C k k, and in the Standard Model they are equal. Their mean uses all three diagonal elements and has a smaller uncertainty. We measure 1.77 plus or minus 0.07. The significance, from twenty million pseudo-experiments, is 5.1 sigma. The expected significance was 5.0, so this is what the Standard Model state gives. The three expressions and the mean are linear in the matrix elements and involve no optimisation.

[click] The other route is the one usually quoted in the literature. For a given state, choose the axes that maximise CHSH. The result is two times the square root of the sum of the two largest eigenvalues of C transpose C. We measure 2.64 plus or minus 0.11, against a bound of 2. Because of the maximisation, the significance cannot be read from a formula: a fluctuation in any direction increases the maximum. So we generated fifty million pseudo-experiments at the bound, each refitted with a linearised step that we validated against the full fit, maximisation and systematic uncertainties included. Five of the fifty million reach the value seen in data. That is 5.2 sigma. The expected significance was 4.5: the measured value is about one standard deviation above the Standard Model one, so part of the 5.2 is a fluctuation in our favour.

[click] So there are two routes: fixed axes, and the best axes with the full statistical treatment. They agree: every expression we tested is above its bound, between 4.1 and 5.2 sigma. To our knowledge this is the first such result for a pair of leptons.
-->
