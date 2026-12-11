---
layout: model
clicks: 2
---

# The obstacle: the neutrinos

::subtitle::

Every <LaTeX formula="\tau" /> decay hides at least one · two to four neutrinos per event, none detected

::stage::

<div class="cols top" style="--cols: 1.05fr 1fr; gap: 30px">
<div>

<v-clicks>

- **What is missing**: the two <LaTeX formula="\tau" /> momenta
  - known energy, <LaTeX formula="E_\tau=\sqrt s/2" />; unknown *direction*
  - without it: no rest frame, no axes, no <LaTeX formula="\cos\theta" />
- **What LEP did in 1997**
  - observables that need no <LaTeX formula="\tau" /> direction
  - the angle between the two decay planes
  - two combinations of the nine <LaTeX formula="C_{ij}" />:

</v-clicks>

<div class="eq" v-click="2"><LaTeX block formula="C_{TT}\propto C_{nn}-C_{rr}\qquad C_{TN}\propto C_{nr}+C_{rn}" /></div>

</div>
<div>

<Tracks :lo="0.5" :hi="1.4" :ticks="[0.6, 0.8, 1.0, 1.2]" label-width="112px" value-width="104px"
  :refs="[0.968, 0.968]"
  :rows="[{ name: 'ALEPH 1997', v: 1.06, e: 0.14, txt: '1.06 ± 0.14', tone: 'old' }, { name: 'DELPHI 1997', v: 0.87, e: 0.225, txt: '0.87 ± 0.23', tone: 'old' }]" />
<p class="note"><LaTeX formula="C_{TT}" /> as published. Grey tick: Standard Model. <LaTeX formula="C_{TN}" />: ALEPH only, <LaTeX formula="0.08\pm0.14" />.<br><b>The full matrix was never measured.</b></p>

</div>
</div>

<div class="src">ALEPH, Phys. Lett. B 405 (1997) 191 · DELPHI, Phys. Lett. B 404 (1997) 194 · proposal: Bernabéu, Rius, Pich, Phys. Lett. B 257 (1991) 219</div>

<!--
The obstacle is the neutrinos. Every tau decay contains at least one neutrino, and the decays to electrons and muons contain two. So in each event there are between two and four neutrinos. They interact so weakly that the detector does not see them at all.

[click] What we lose is the momentum of each tau. At an electron-positron collider we do know its energy: it is half of the collision energy. What we do not know is its direction. And without the direction there is no rest frame, the axes k, r and n are not defined, and the cosines of the previous slide cannot be computed.

[click] The LEP experiments knew this. Their solution was to find observables that do not need the tau direction. One can show that the angle between the two decay planes, which is built only from visible particles, is sensitive to two particular combinations of the correlation matrix. They are called C T T and C T N.

On the right is what was published in 1997. ALEPH measured C T T with a precision of 0.14. DELPHI, the experiment whose data we use, with 0.23. The grey tick is the Standard Model.

That was the state of the art, and it stayed so. Two combinations of the nine correlations, at the level of fifteen to twenty-five per cent. The full matrix was never measured, and with two numbers one cannot say anything about entanglement.

To do better, one has to do what was avoided in 1997: reconstruct the neutrinos.
-->
