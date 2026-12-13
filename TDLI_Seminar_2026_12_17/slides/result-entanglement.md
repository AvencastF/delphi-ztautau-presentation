---
layout: model
clicks: 1
---

# Result: entanglement and steering <span class="prelim">preliminary</span>

::stage::

<div class="r2">
<div>
<h2>Entanglement witness · separable states: <LaTeX formula="W\le0" /></h2>
<Tracks :lo="-0.4" :hi="2" :bound="0" :ticks="[0.5, 1, 1.5]" bound-label="0" label-width="170px" value-width="110px" sig-width="70px"
  :refs="[1.534, 0.767]"
  :rows="[{ f: 'C_{kk}+C_{nn}-C_{rr}-1', v: 1.483, e: 0.098, txt: '1.48 ± 0.10', sig: '≫ 5σ' }, { f: '\\mathcal{C}[\\rho]', sub: 'concurrence, Wootters', v: 0.640, e: 0.059, txt: '0.64 ± 0.06', sig: '' }]" />
</div>
<div>
<div class="rp card"><b>Entanglement: <LaTeX formula="\gg5\sigma" /></b><p>witness <strong><LaTeX formula="W=1.48\pm0.10" /></strong>; SM Ref. 1.53</p><p><strong><LaTeX formula="15\sigma" /></strong> from the fit</p><p>pseudo-experiments: <strong>0 of 20,000</strong> beyond</p></div>
<div class="rp card" style="margin-top:10px"><b>Concurrence, from the full <LaTeX formula="\rho" /></b><p><strong><LaTeX formula="0.64\pm0.06" /></strong>; SM Ref. 0.77</p><p>68% interval, pseudo-experiments: <strong>0.66 to 0.74</strong></p></div>
</div>
<div v-click="1">
<h2>Steering · unsteerable states: <LaTeX formula="\lVert C\rVert\le1" /></h2>
<Tracks :lo="0.6" :hi="1.8" :bound="1" :ticks="[0.8, 1.2, 1.6]" bound-label="1" label-width="170px" value-width="110px" sig-width="70px"
  :refs="[1.475]"
  :rows="[{ f: '\\lVert C\\rVert', sub: 'Costa, Angelo, PRA 93 (2016) 020103', v: 1.468, e: 0.057, txt: '1.47 ± 0.06', sig: '8.3σ' }]" />
</div>
<div class="rp card" v-click="1"><b>Steering: <LaTeX formula="8.3\sigma" /></b><p><strong><LaTeX formula="\lVert C\rVert=1.47\pm0.06" /></strong>; SM Ref. 1.48</p><p><strong>first above <LaTeX formula="5\sigma" /></strong> at a collider, to our knowledge</p><p><LaTeX formula="t\bar t" />: <LaTeX formula="3.6\sigma" />, Afik et al., PRD 113 (2026) 096015</p></div>
</div>

<p class="rline" style="margin-top:18px">Shaded: region of separable (unsteerable) states · grey tick: SM Ref. · uncertainties: statistical and systematic</p>

<!--
Now the quantum-information reading. First, entanglement. The witness is the sum of the three diagonal elements with the appropriate signs, minus one. For any separable state it is zero or negative: that is the shaded region. We measure 1.48 plus or minus 0.10. The Standard Model value is 1.53.

That is fifteen standard deviations from the bound, from the fit. As a check we also generated twenty thousand pseudo-experiments under the hypothesis of a separable state, and none comes close to the data. I simply quote: far beyond five sigma. The two taus are entangled.

[click] Second, steering. The criterion is that the norm of the correlation matrix exceeds one. We measure 1.47 plus or minus 0.06, more than eight standard deviations above the bound. This significance is from the fit, with the usual Gaussian propagation of the uncertainty. The norm is a non-linear function, so there is a small upward bias, about a fifth of a sigma, which does not change the conclusion.

To our knowledge this is the first observation of steering above five sigma at a collider. There is one earlier result, an analysis of published LHC top-quark measurements, at 3.6 sigma.

[click] In both cases the measured value sits on the Standard Model prediction and far from the bound.
-->

<style>
.r2 { display:grid; grid-template-columns:minmax(0, 1.5fr) minmax(0, 1fr); gap:26px 30px; align-items:center; margin-top:8px; }
.r2 h2 { margin-top:0; } .r2 .rp { margin:0; }
</style>
