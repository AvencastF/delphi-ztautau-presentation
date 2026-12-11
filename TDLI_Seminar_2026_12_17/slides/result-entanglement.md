---
layout: model
clicks: 2
---

# The pair is entangled, and steerable <span class="prelim">preliminary</span>

::subtitle::

Two properties of the measured state, each against a bound that no state outside the class can pass

::stage::

<div class="cols top" style="--cols: 1.5fr 1fr; gap: 34px">
<div>

## Entanglement witness · bound 0

<Tracks :lo="-0.4" :hi="2" :bound="0" :ticks="[0.5, 1, 1.5]" bound-label="0" label-width="150px" value-width="110px" sig-width="92px"
  :refs="[1.534]"
  :rows="[{ f: 'C_{kk}+C_{nn}-C_{rr}-1', v: 1.483, e: 0.098, txt: '1.48 ± 0.10', sig: '≫ 5σ', cap: '0 of 20,000 toys' }]" />

<div v-click="1">

## Steering · bound 1

<Tracks :lo="0.6" :hi="1.8" :bound="1" :ticks="[0.8, 1.2, 1.4, 1.6]" bound-label="1" label-width="150px" value-width="110px" sig-width="92px"
  :refs="[1.475]"
  :rows="[{ f: '\\lVert C\\rVert', sub: 'three measurement settings', v: 1.468, e: 0.057, txt: '1.47 ± 0.06', sig: '8.3σ', cap: 'from the fit' }]" />

</div>
</div>
<div>

- **Entangled**: 15 standard deviations from the bound
  - a linear function of three coefficients
  - the concurrence is <LaTeX formula="0.74\pm0.05" />

<v-click at="1">

- **Steerable**: 8 standard deviations
  - first observation above <LaTeX formula="5\sigma" /> at a collider
  - top-quark pairs: <LaTeX formula="3.6\sigma" />, from LHC data

</v-click>

<p class="note" v-click="2">Shaded: excluded for separable (non-steerable) states. Grey tick: Standard Model. Uncertainties are statistical and systematic together.</p>

</div>
</div>

<div class="src">Steering criterion: Costa, Angelo, Phys. Rev. A 93 (2016) 020103 · top quarks: Afik et al., Phys. Rev. D 113 (2026) 096015</div>

<!--
Now the quantum-information reading. First, entanglement. The witness is the sum of the three diagonal elements with the appropriate signs, minus one. For any separable state it is zero or negative: that is the shaded region. We measure 1.48 plus or minus 0.10. The Standard Model value is 1.53.

That is fifteen standard deviations from the bound. We also generated twenty thousand pseudo-experiments under the hypothesis of a separable state, and none comes close to the data. I simply quote: far beyond five sigma. The two taus are entangled. The concurrence, the standard measure of two-qubit entanglement, is 0.74, where 1 is a maximally entangled state.

[click] Second, steering. The criterion is that the norm of the correlation matrix exceeds one. We measure 1.47 plus or minus 0.06, more than eight standard deviations above the bound. This significance is from the fit, with the usual Gaussian propagation of the uncertainty. The norm is a non-linear function, so there is a small upward bias, about a sixth of a sigma, which does not change the conclusion.

To our knowledge this is the first observation of steering above five sigma at a collider. There is one earlier result, an analysis of published LHC top-quark measurements, at 3.6 sigma.

[click] In both cases the measured value sits on the Standard Model prediction and far from the bound.
-->
