---
layout: model
clicks: 3
---

# Result: expected significance by reconstruction step

::stage::

<p class="rq"><b>Question</b>Which of the results require the new reconstruction?</p>

<SignifSteps :step="$clicks" />

<div class="g3" v-click="3">
<div class="rp card"><b>Entanglement witness</b><p>classical: <strong>Exp. <LaTeX formula="3.9\sigma" /></strong></p><p>nominal: <strong>Exp. <LaTeX formula="16.6\sigma" /></strong></p></div>
<div class="rp card"><b>Optimal CHSH</b><p>classical: <strong>no sensitivity</strong></p><p>nominal: <strong>Exp. <LaTeX formula="4.9\sigma" /></strong></p></div>
<div class="rp card"><b>Significances on this slide</b><p>linear, expected fit, statistical only</p><p>CHSH, toys: Exp. <LaTeX formula="4.5\sigma" />, <strong>Obs. <LaTeX formula="5.2\sigma" /></strong></p></div>
</div>

<!--
Slide 35 showed where the precision on the transverse correlations comes from. This slide asks the same question for the two headline results: which of them would exist without the new reconstruction?

The same events, reconstructed in four ways, each with an expected fit, statistical uncertainties only. The first row is a classical reconstruction: the tau axis from the visible particles, and for the rho only its direction. The witness would be at 3.9 standard deviations: evidence, not an observation. And the CHSH test has no sensitivity: the fit is nearly flat in that direction.

[click] With the full rho polarimeter, the charged and the neutral pion used separately: 10.8 sigma for the witness, 3.1 for CHSH.

[click] With the tau frame from EveNet, one solution per event: 14.1 and 4.2.

[click] With sixteen solutions per event, the nominal analysis: 16.6 and 4.9.

So the observation of entanglement needs the full polarimeter, and the CHSH result needs both the polarimeter and the neutrino reconstruction.

A caveat on the numbers: these are linear significances from the expected fit. They are right for comparing the rows. The significances we quote for CHSH come from pseudo-experiments: 4.5 expected, 5.2 observed. The steps also depend on their order.
-->

<style>
.g3 { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:14px; margin-top:14px; } .g3 .rp { margin:0; }
</style>
