---
layout: model
clicks: 1
---

# Result: transverse spin correlations <span class="prelim">preliminary</span>

::stage::

<div class="cols top" style="--cols: minmax(0, 1.12fr) minmax(0, 1fr); gap: 28px">
<div>

## <LaTeX formula="C_{TT}=(C_{nn}-C_{rr})/2D" />

<Tracks :lo="0.5" :hi="1.4" :ticks="[0.6, 0.8, 1.0, 1.2]" label-width="104px" value-width="104px"
  :refs="[0.968, 0.968, 0.968, 0.968]"
  :rows="[{ name: 'This work', v: 0.895, e: 0.050, txt: '0.895 ± 0.050' }, { name: 'ALEPH 1997', v: 1.06, e: 0.14, txt: '1.06 ± 0.14', tone: 'old' }, { name: 'DELPHI 1997', v: 0.87, e: 0.225, txt: '0.87 ± 0.23', tone: 'old' }, { name: 'PDG average', v: 1.01, e: 0.12, txt: '1.01 ± 0.12', tone: 'old' }]" />

<h2 style="margin-top:20px"><LaTeX formula="C_{TN}=(C_{nr}+C_{rn})/2D" /></h2>

<Tracks :lo="-0.4" :hi="0.4" :ticks="[-0.2, 0, 0.2]" label-width="104px" value-width="104px"
  :refs="[0.013, 0.013]"
  :rows="[{ name: 'This work', v: 0.005, e: 0.051, txt: '0.005 ± 0.051' }, { name: 'ALEPH 1997', v: 0.08, e: 0.14, txt: '0.08 ± 0.14', tone: 'old' }]" />

<p class="rline">Grey tick: SM Ref. · <LaTeX formula="D=0.79" />: angular factor averaged over the selection</p>

</div>
<div>
<div class="rp card"><b>Precision on <LaTeX formula="C_{TT}" /></b><p>4.5 times better than DELPHI 1997 (1992–1994 data)</p><p>2.4 times better than the PDG average</p></div>
<div v-click="1">
<PrecisionSteps />
<p class="rline">Information on <LaTeX formula="C_{TT}" />: ×8.4 in total; factors depend on the order</p>
</div>
</div>
</div>

<div class="rsrc">ALEPH, Phys. Lett. B 405 (1997) 191 · DELPHI, Phys. Lett. B 404 (1997) 194 · PDG average: Particle Data Group, Phys. Rev. D 110 (2024) 030001, Z boson listings</div>

<!--
First, a comparison with history. From our matrix we can compute the two quantities that LEP measured in 1997. C T T is the difference of the two transverse diagonal elements, divided by a factor D that accounts for the average over the scattering angle. C T N is the corresponding off-diagonal combination.

We find C T T equal to 0.895 plus or minus 0.050. The Standard Model value is 0.97; we are one and a half sigma below.

[click] Compare the uncertainties. DELPHI published 0.23, from its data of 1992 to 1994. We obtain 0.05 from DELPHI data of 1992 to 1995: more than four times more precise. ALEPH had 0.14. The world average of the two is 0.12. One experiment's data, reanalysed, are now 2.4 times more precise than the combination of what was published.

For C T N, which only ALEPH measured, to 0.14, we reach 0.05.

[click] Part of this is simply more events: one more year, and every decay mode. But a factor four in precision is a factor sixteen in statistics, and no selection gives you that. On the same events, the reconstruction alone is worth a factor eight in information: the full information of the rho decay, and the inferred neutrinos. I will show that in a moment.
-->
