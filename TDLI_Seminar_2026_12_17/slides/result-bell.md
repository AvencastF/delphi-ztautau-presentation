---
layout: model
clicks: 3
---

# Bell-nonlocal: every expression, side by side <span class="prelim">preliminary</span>

::subtitle::

CHSH combinations evaluated on the measured state · with axes fixed in advance, and maximised over the axes

::stage::

<div class="cols top" style="--cols: 1.62fr 1fr; gap: 30px">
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
</div>
<div>

- **Fixed axes**: set by the form of the Standard Model state
  - linear in <LaTeX formula="C" />: no bias from maximising
  - <LaTeX formula="|C_{kk}-C_{rr}|" />: the test defined in advance, <LaTeX formula="4.1\sigma" />

<v-click at="1">

- **Mean of the first two**: all three diagonal elements
  - <LaTeX formula="5.1\sigma" />, expected <LaTeX formula="5.0\sigma" />

</v-click>
<v-click at="2">

- **Best axes**: the largest value the state allows
  - <LaTeX formula="5.2\sigma" />, expected <LaTeX formula="4.5\sigma" />

</v-click>
<v-click at="3">

- **Two routes, one conclusion**
  - every tested expression is above the bound, <LaTeX formula="4.1\sigma" /> to <LaTeX formula="5.2\sigma" />
  - first in a pair of leptons

</v-click>

</div>
</div>

<!--
Now the strongest property. The CHSH combination involves four correlations, between two measurement axes on each side. For a state with a diagonal correlation matrix like ours, natural choices of axes give simple expressions.

Take the axes in the k-r plane. CHSH exceeds two when the absolute value of C k k minus C r r exceeds the square root of two. We measure 1.75. The significance, from ten million pseudo-experiments, is 4.1 sigma.

Take the k-n plane instead: C k k plus C n n. We measure 1.79, five sigma from the fit.

The third pair, n-r, is not expected to show a violation: the Standard Model value is 1.54, barely above the bound, and we measure 1.42. It is shown for completeness and we make no test of it.

[click] The two useful expressions share C k k, and in the Standard Model they are equal. Their mean uses all three diagonal elements and has a smaller uncertainty. We measure 1.77 plus or minus 0.07. The significance, from twenty million pseudo-experiments, is 5.1 sigma. The expected significance was 5.0, so this is what the Standard Model state gives. I want you to know the order of things: the first expression is the test we had defined before the fit to data. The second and the mean were added to the report afterwards. They are linear in the matrix elements and involve no optimisation, but they were not defined in advance.

[click] The other route is the one usually quoted in the literature. For a given state, choose the axes that maximise CHSH. The result is two times the square root of the sum of the two largest eigenvalues of C transpose C. We measure 2.64 plus or minus 0.11, against a bound of 2. Because of the maximisation, the significance cannot be read from a formula: a fluctuation in any direction increases the maximum. So we generated fifty million pseudo-experiments at the bound, each refitted with a linearised step that we validated against the full fit, maximisation and systematic uncertainties included. Five of the fifty million reach the value seen in data. That is 5.2 sigma. The expected significance was 4.5: the measured value is about one standard deviation above the Standard Model one, so part of the 5.2 is a fluctuation in our favour.

[click] So there are two routes: axes fixed in advance, and the best axes with the full statistical treatment. They agree: every expression we tested is above its bound, between 4.1 and 5.2 sigma. To our knowledge this is the first such result for a pair of leptons.
-->
