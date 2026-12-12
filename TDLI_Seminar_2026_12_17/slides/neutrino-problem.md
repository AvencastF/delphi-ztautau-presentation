---
layout: model
clicks: 3
---

# The obstacle: the neutrinos

::subtitle::

Every <LaTeX formula="\tau" /> decay hides at least one · two to four neutrinos per event, none detected

::stage::

<div class="cols top" style="--cols: 1fr 1.05fr; gap: 34px">
<div>

- **What the neutrinos take away**: the <LaTeX formula="\tau" /> direction
  - the energy is known, <LaTeX formula="E_\tau=\sqrt s/2" />; the *direction* is not
  - no rest frame, no axes <LaTeX formula="n,r,k" />, no <LaTeX formula="\cos\theta" />

<v-clicks>

- **LEP, 1997: go around the neutrinos**
  - no attempt to reconstruct them
  - use only what is seen: the angle between the two decay planes
- **The price**: 2 numbers out of 9
  - <LaTeX formula="C_{TT}\propto C_{nn}-C_{rr}" /> and <LaTeX formula="C_{TN}\propto C_{nr}+C_{rn}" />
  - not enough to test entanglement
- **To get the full matrix**: reconstruct the neutrinos

</v-clicks>

</div>
<div v-click="2">

## Measured in 1997, without the neutrinos

<Tracks :lo="0.5" :hi="1.4" :ticks="[0.6, 0.8, 1.0, 1.2]" label-width="150px" value-width="104px"
  :refs="[0.968, 0.968]"
  :rows="[{ f: 'C_{TT}', sub: 'ALEPH', v: 1.06, e: 0.14, txt: '1.06 ± 0.14', tone: 'plain' }, { f: 'C_{TT}', sub: 'DELPHI', v: 0.87, e: 0.225, txt: '0.87 ± 0.23', tone: 'plain' }]" />

<div style="height:10px"></div>

<Tracks :lo="-0.4" :hi="0.4" :ticks="[-0.2, 0, 0.2]" label-width="150px" value-width="104px"
  :refs="[0.013]"
  :rows="[{ f: 'C_{TN}', sub: 'ALEPH', v: 0.08, e: 0.14, txt: '0.08 ± 0.14', tone: 'plain' }]" />

<p class="note">ALEPH and DELPHI were two of the four LEP experiments. Grey tick: Standard Model.<br><b>The only two measurements of the transverse spin correlations of <LaTeX formula="\tau" /> pairs at the <LaTeX formula="Z" />.</b></p>

</div>
</div>

<div class="src">ALEPH, Phys. Lett. B 405 (1997) 191 · DELPHI, Phys. Lett. B 404 (1997) 194 · proposal: Bernabéu, Rius, Pich, Phys. Lett. B 257 (1991) 219</div>

<!--
The obstacle is the neutrinos. Every tau decay contains at least one neutrino, and the decays to electrons and muons contain two. So in each event there are between two and four neutrinos. They interact so weakly that the detector does not see them at all.

What the neutrinos take away is the direction of each tau. At an electron-positron collider we do know the tau energy: it is half of the collision energy. What we do not know is where it was going. For decays to hadrons it is known up to a cone around the visible particles, and that is not enough for the angles we need. And without the direction there is no rest frame, the axes k, r and n are not defined, and the cosines of the previous slide cannot be computed.

[click] The LEP experiments knew this, and their answer was to go around the problem. They did not try to reconstruct the neutrinos. Instead they looked for an observable that can be built from the visible particles alone and is still sensitive to the spin correlations. There is one: the angle between the two decay planes.

[click] On the right is what came out, in 1997. ALEPH and DELPHI were two of the four experiments at LEP; DELPHI is the one whose data we use. ALEPH measured C T T with a precision of 0.14, and DELPHI with 0.23. ALEPH also measured C T N. The grey tick is the Standard Model.

But going around the neutrinos has a price. That observable is sensitive to only two combinations of the nine correlations: C T T, which is the difference of the two transverse diagonal elements, and C T N. Two numbers out of nine. With two numbers one cannot reconstruct the state, and one cannot say anything about entanglement.

And this is where it stayed. These are the only two measurements of the transverse spin correlations of tau pairs at the Z, and it stayed so for almost thirty years.

[click] To get the full matrix there is no way around: one has to reconstruct the neutrinos. That is what the rest of this talk is about.
-->
