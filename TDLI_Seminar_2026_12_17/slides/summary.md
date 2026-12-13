---
layout: model
clicks: 1
---

# Summary and outlook <span class="prelim">preliminary</span>

::stage::

<SummaryArt />

<div class="cols top" style="--cols: 1.12fr 1fr; gap: 30px; padding-top:12px">
<div>
<div class="rp card"><b>Spin density matrix of <LaTeX formula="\tau^+\tau^-" />: 15 coefficients</b><p>DELPHI open data 1992–1995; <strong>37,894 events</strong> in the signal region</p><p>unconstrained fit; all coefficients <strong>within <LaTeX formula="2\sigma" /></strong> of the SM Ref.</p><p><LaTeX formula="C_{TT}" />: <strong>4.5 times more precise</strong> than DELPHI 1997</p></div>
<div class="rp card"><b>Entanglement, steering, Bell nonlocality</b><p>entanglement <strong><LaTeX formula="\gg5\sigma" /></strong>, steering <strong><LaTeX formula="8.3\sigma" /></strong></p><p>CHSH violation: <strong>Obs. <LaTeX formula="4.1\sigma" /> to <LaTeX formula="5.2\sigma" /></strong></p><p><strong>first in a lepton pair</strong></p></div>
<div class="rp card"><b>Foundation model in the reconstruction</b><p>EveNet: pretrained on LHC simulation, fine-tuned to DELPHI</p><p>decay-mode classification and neutrino momenta</p></div>
</div>
<div v-click="1" class="path">
<div class="step s1"><b>Publication</b><p>paper in preparation</p></div>
<div class="step s2"><b>New physics with the measured matrix</b><p>anomalous couplings of the <LaTeX formula="\tau" />, CP violation</p></div>
<div class="step s3"><b>Archived data: ALEPH, L3, OPAL</b><p>new reconstruction methods on existing data</p></div>
<div class="step s5"><b>Z factories: CEPC, FCC-ee</b><p><LaTeX formula="10^{12}" /> <LaTeX formula="Z" /> bosons: <strong><LaTeX formula="2\times10^{5}" /> times</strong> this sample</p><p>statistical uncertainty on <LaTeX formula="C_{ij}" />: <strong><LaTeX formula="0.055\to1\times10^{-4}" /></strong></p><p class="hint">scaled as <LaTeX formula="1/\sqrt{N}" />; same selection and reconstruction assumed</p></div>
</div>
</div>

<!--
Let me summarise.

We have measured the complete spin density matrix of tau pairs produced at the Z pole, fifteen coefficients, on DELPHI open data from 1992 to 1995, with about thirty-eight thousand events in the signal region. The fit is unconstrained, and all fifteen coefficients agree with the Standard Model reference within two sigma. On the transverse correlation that LEP measured, C_TT, the uncertainty is 4.5 times smaller than in the DELPHI publication of 1997, and 2.4 times smaller than the PDG average.

The measured state is entangled, steerable and Bell-nonlocal. Entanglement is far beyond five sigma, steering is at 8.3 sigma, and the CHSH violation is between 4.1 and 5.2 sigma, depending on the expression. These are the first such results for a pair of leptons. They are preliminary.

The reconstruction uses a foundation model, pretrained on LHC simulation and fine-tuned to DELPHI. It provides the decay-mode classification and the neutrino momenta. The result itself comes from the likelihood fit, with simulation templates, control regions and systematic uncertainties.

[click] What is next? First the publication. Then the matrix as a probe of new physics: the fifteen coefficients are sensitive to anomalous couplings of the tau to the Z, the weak dipole moments, and to CP violation. The off-diagonal correlations, which are close to zero in the Standard Model, are each measured with an uncertainty of 0.06.

Further ahead, the same method can be applied to more data. ALEPH, L3 and OPAL recorded similar samples. A future Z factory, CEPC or FCC-ee, would produce of the order of ten to the twelve Z bosons. That is about two hundred thousand times the sample used here: our data correspond to about 160 thousand tau pairs produced, or five million Z decays. Scaling the statistical uncertainty with the square root of the number of events, with the same selection and reconstruction, the uncertainty on each spin correlation would go from 0.055 to about one part in ten thousand. This is statistics only; at that level the systematic uncertainties and the theory reference would decide the precision.

Finally, the data used here were recorded thirty years ago. The gain in precision comes from the reconstruction, not from new data, and the same can be tried on other archived datasets.

Thank you.
-->

<style>
.cols { position:relative; z-index:1; }
.rp { margin-bottom:20px; } .rp > b { font-size:19px; } .rp > p { font-size:15.4px; line-height:1.65; }
.rp.card { padding:12px 16px 13px; background:color-mix(in srgb, #f1efea 90%, transparent) !important; }
.path { position:relative; padding-left:44px; margin-top:2px; }
.path::before { content:''; position:absolute; left:15px; top:20px; bottom:62px; width:2px; background:var(--brass); }
.step { position:relative; margin-bottom:22px; padding:7px 14px 8px; background:color-mix(in srgb, var(--paper) 86%, transparent); border-radius:3px; }
.step > b { display:block; font-size:17.5px; color:var(--burgundy); white-space:nowrap; }
.step > p { margin:1px 0 0 !important; font-size:15px; line-height:1.5; white-space:nowrap; }
.step::before { content:''; position:absolute; top:50%; left:-28px; width:var(--d); height:var(--d); transform:translate(-50%, -50%); border-radius:50%; border:2px solid var(--brass); background:var(--paper); box-sizing:border-box; }
.s1 { --d:10px; } .s2 { --d:13px; } .s3 { --d:17px; } .s4 { --d:22px; } .s5 { --d:30px; }
.step > p.hint { font-size:11.5px; color:var(--model-muted); }
.step > p strong { color:var(--ink); }
.s5::before { background:color-mix(in srgb, var(--brass) 30%, var(--paper)); }
</style>
