---
layout: model
clicks: 2
---

# Transverse correlations, then and now <span class="prelim">preliminary</span>

::subtitle::

The two quantities LEP measured in 1997, from the same kind of data

::stage::

<div class="cols top" style="--cols: 1.45fr 1fr; gap: 34px">
<div>

## <LaTeX formula="C_{TT}=(C_{nn}-C_{rr})/2D" />

<Tracks :lo="0.5" :hi="1.4" :ticks="[0.6, 0.8, 1.0, 1.2]" label-width="118px" value-width="112px"
  :refs="[0.968, 0.968, 0.968]"
  :rows="[{ name: 'This work', v: 0.895, e: 0.050, txt: '0.895 ± 0.050' }, { name: 'ALEPH 1997', v: 1.06, e: 0.14, txt: '1.06 ± 0.14', tone: 'old' }, { name: 'DELPHI 1997', v: 0.87, e: 0.225, txt: '0.87 ± 0.23', tone: 'old' }]" />

## <LaTeX formula="C_{TN}=(C_{nr}+C_{rn})/2D" />

<Tracks :lo="-0.4" :hi="0.4" :ticks="[-0.2, 0, 0.2]" label-width="118px" value-width="112px"
  :refs="[0.013, 0.013]"
  :rows="[{ name: 'This work', v: 0.005, e: 0.051, txt: '0.005 ± 0.051' }, { name: 'ALEPH 1997', v: 0.08, e: 0.14, txt: '0.08 ± 0.14', tone: 'old' }]" />

</div>
<div>

<div class="tiles" style="--n: 1; gap: 16px" v-click="1">
<div><b>&gt; 4×</b><strong>more precise than DELPHI’s own result</strong><span>on <LaTeX formula="C_{TT}" />, DELPHI data 1992–1995</span></div>
<div><b>2.4×</b><strong>more precise than the world average</strong><span><LaTeX formula="1.01\pm0.12" /></span></div>
</div>

<p class="note" v-click="2"><b>Same detector, one more year.</b> DELPHI’s 1997 result used 1992–1994; we add 1995 and keep every decay mode. Most of the gain is in the reconstruction: the full <LaTeX formula="\rho" /> analyser and the inferred neutrinos.<br><LaTeX formula="D=0.79" />: average over the scattering angle in our selection. Grey tick: Standard Model.</p>

</div>
</div>

<div class="src">ALEPH, Phys. Lett. B 405 (1997) 191 · DELPHI, Phys. Lett. B 404 (1997) 194</div>

<!--
First, a comparison with history. From our matrix we can compute the two quantities that LEP measured in 1997. C T T is the difference of the two transverse diagonal elements, divided by a factor D that accounts for the average over the scattering angle. C T N is the corresponding off-diagonal combination.

We find C T T equal to 0.895 plus or minus 0.050. The Standard Model value is 0.97; we are one and a half sigma below.

[click] Compare the uncertainties. DELPHI published 0.23, from its data of 1992 to 1994. We obtain 0.05 from DELPHI data of 1992 to 1995: more than four times more precise. ALEPH had 0.14. The world average of the two is 0.12. One experiment's data, reanalysed, are now 2.4 times more precise than the combination of what was published.

For C T N, which only ALEPH measured, to 0.14, we reach 0.05.

[click] Part of this is simply more events: one more year, and every decay mode. But a factor four in precision is a factor sixteen in statistics, and no selection gives you that. On the same events, the reconstruction alone is worth a factor eight in information: the full information of the rho decay, and the inferred neutrinos. I will show that in a moment.
-->
