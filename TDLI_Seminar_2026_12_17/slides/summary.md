---
layout: model
clicks: 1
---

# Summary and outlook <span class="prelim">preliminary</span>

::stage::

<div class="cols top" style="--cols: 1.12fr 1fr; gap: 30px; padding-top:12px">
<div>
<div class="rp card"><b>Spin density matrix of <LaTeX formula="\tau^+\tau^-" />: 15 coefficients</b><p>DELPHI open data 1992–1995; <strong>37,894 events</strong> in the signal region</p><p>unconstrained fit; all coefficients <strong>within <LaTeX formula="2\sigma" /></strong> of the SM Ref.</p><p><LaTeX formula="C_{TT}" />: <strong>4.5 times more precise</strong> than DELPHI 1997</p></div>
<div class="rp card"><b>Entanglement, steering, Bell nonlocality</b><p>entanglement <strong><LaTeX formula="\gg5\sigma" /></strong>, steering <strong><LaTeX formula="8.3\sigma" /></strong></p><p>CHSH violation: <strong>Obs. <LaTeX formula="4.1\sigma" /> to <LaTeX formula="5.2\sigma" /></strong></p><p><strong>first in a lepton pair</strong></p></div>
<div class="rp card"><b>Foundation model in the reconstruction</b><p>EveNet: pretrained on LHC simulation, fine-tuned to DELPHI</p><p>decay-mode classification and neutrino momenta</p></div>
</div>
<div v-click="1" class="rcol">
<div class="rp"><b>Next steps</b><p>publication of the measurement</p><p>anomalous couplings of the <LaTeX formula="\tau" />, CP violation</p></div>
<div class="rp"><b>Outlook: the same method on more data</b><p>ALEPH, L3, OPAL</p><p>Belle II and BESIII, at lower <LaTeX formula="\sqrt s" /></p><p>CEPC, FCC-ee: <LaTeX formula="10^{12}" /> <LaTeX formula="Z" /> bosons</p></div>
<div class="rp"><b>Archived data</b><p>new reconstruction methods on existing data</p></div>
</div>
</div>

<!--
Let me summarise.

We have measured the complete spin density matrix of tau pairs produced at the Z pole, fifteen coefficients, on DELPHI open data from 1992 to 1995, with about thirty-eight thousand events in the signal region. The fit is unconstrained, and all fifteen coefficients agree with the Standard Model reference within two sigma. On the transverse correlation that LEP measured, C_TT, the uncertainty is 4.5 times smaller than in the DELPHI publication of 1997, and 2.4 times smaller than the PDG average.

The measured state is entangled, steerable and Bell-nonlocal. Entanglement is far beyond five sigma, steering is at 8.3 sigma, and the CHSH violation is between 4.1 and 5.2 sigma, depending on the expression. These are the first such results for a pair of leptons. They are preliminary.

The reconstruction uses a foundation model, pretrained on LHC simulation and fine-tuned to DELPHI. It provides the decay-mode classification and the neutrino momenta. The result itself comes from the likelihood fit, with simulation templates, control regions and systematic uncertainties.

[click] What is next? First the publication. Then the matrix as a probe of new physics: the fifteen coefficients are sensitive to anomalous couplings of the tau to the Z, the weak dipole moments, and to CP violation. The off-diagonal correlations, which are close to zero in the Standard Model, are each measured with an uncertainty of 0.06.

Further ahead, the same method can be applied to more data. ALEPH, L3 and OPAL recorded similar samples. Belle II and BESIII have tau pairs at lower energy. A future Z factory, CEPC or FCC-ee, would produce of the order of ten to the twelve Z bosons, and this measurement would become a precision test.

Finally, the data used here were recorded thirty years ago. The gain in precision comes from the reconstruction, not from new data, and the same can be tried on other archived datasets.

Thank you.
-->

<style>
.rp { margin-bottom:20px; } .rp > b { font-size:19px; } .rp > p { font-size:15.4px; line-height:1.65; } .rp.card { padding:12px 16px 13px; }
.rcol .rp { margin-bottom:46px; } .rcol .rp > p { line-height:1.95; }
</style>
