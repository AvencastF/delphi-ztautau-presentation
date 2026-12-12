---
layout: model
clicks: 3
---

# The measured spin density matrix <span class="prelim">preliminary</span>

::stage::

<div class="cols top" style="--cols: 1fr 1fr; gap: 30px">
<div>
<SpinMatrix title="Correlation matrix C · measured"
  :c="[[0.73, -0.06, 0.01], [0.07, -0.69, 0.06], [0.07, -0.03, 1.06]]"
  :e="[[0.05, 0.06, 0.06], [0.06, 0.06, 0.06], [0.06, 0.06, 0.06]]" />
<p class="note" style="margin-top:12px">Value ± total uncertainty, all from one fit to data. Reference: Standard Model simulation (KKMC) in the same selection, <LaTeX formula="|\cos\Theta|<0.59" />, where the angular factor averages to <LaTeX formula="D=0.79" />. Polarisations: <LaTeX formula="B^+_k=0.118\pm0.025" />, <LaTeX formula="B^-_k=0.095\pm0.025" /> (reference 0.14); the four transverse components are each measured to <LaTeX formula="\pm0.02" /> and compatible with zero.</p>
</div>
<div>

<v-clicks>

- **The diagonal correlations are large**
  - <LaTeX formula="C_{nn}=0.73" />, <LaTeX formula="C_{rr}=-0.69" />, <LaTeX formula="C_{kk}=1.06" />
  - reference: 0.77, −0.77, 1.00
- **The six off-diagonal elements**: compatible with zero
- **Agreement with the Standard Model**
  - every coefficient within <LaTeX formula="2\sigma" /> of its reference value
  - uncertainties dominated by the size of the data sample

</v-clicks>

</div>
</div>

<!--
This is the measured correlation matrix. Nine numbers, each with its total uncertainty, statistical and systematic together. Blue is positive, red is negative.

[click] The pattern of the Standard Model is there. The diagonal: plus 0.73, minus 0.69, plus 1.06, where the reference is plus 0.77, minus 0.77, plus 1.00. The reference is the Standard Model matrix I showed at the start, now with numbers: it comes from our simulation, which uses KKMC, the standard generator for this process, in the same selection as the data. We keep taus at large angle to the beam, where the angular factor D averages to 0.79. Each is measured to about 0.05 or 0.06.

[click] The six off-diagonal elements are compatible with zero, as expected.

[click] All fifteen coefficients agree with their Standard Model reference values within two standard deviations. The largest differences are 1.8 and 1.6 sigma, which for fifteen numbers is what one expects.

A remark for the experts: C k k is 1.06 plus or minus 0.06. The fit is linear and unconstrained, so a coefficient can fluctuate above one. It is one standard deviation from the reference, 0.997.

The polarisations along the flight direction are 0.12 and 0.10, each with an uncertainty of 0.025, for a reference of 0.14. The transverse polarisations are compatible with zero.

This table is the measurement. Everything that follows is a function of these numbers and of their covariance matrix.
-->
