---
layout: model
clicks: 3
---

# The neutrinos are not detected

::stage::

<div class="cols top" style="--cols: minmax(0, 1fr) minmax(0, 1.08fr); gap: 30px">
<div>

- **The neutrinos hide the <LaTeX formula="\tau" /> direction**
  - the <LaTeX formula="\tau" /> energy is known: <LaTeX formula="E_\tau=\sqrt s/2" />
  - its *direction* is not
  - no rest frame, no axes <LaTeX formula="n,r,k" />, no <LaTeX formula="\cos\theta" />

<v-clicks>

- **LEP, 1997: measured without the neutrinos**
  - only the visible particles are used
  - observable: the angle between the two decay planes
- **Only 2 of the 9 correlations are accessible**
  - <LaTeX formula="C_{TT}" /> and <LaTeX formula="C_{TN}" />, defined on the right
  - not enough to test entanglement
- **The full matrix needs the neutrinos**

</v-clicks>

</div>
<div v-click="2">

<div class="defn"><h4><LaTeX formula="C_{TT}" />: transverse–transverse correlation</h4>
<p>from <LaTeX formula="C_{nn}-C_{rr}" />, with the angular dependence divided out</p>
<p><LaTeX formula="=\dfrac{|a|^2-|v|^2}{|a|^2+|v|^2}" />: axial against vector <LaTeX formula="Z" /> coupling. Standard Model: 0.99</p></div>

<Tracks :lo="0.5" :hi="1.4" :ticks="[0.6, 0.8, 1.0, 1.2]" label-width="150px" value-width="104px"
  :refs="[0.968, 0.968]"
  :rows="[{ f: 'C_{TT}', sub: 'ALEPH', v: 1.06, e: 0.14, txt: '1.06 ± 0.14', tone: 'plain' }, { f: 'C_{TT}', sub: 'DELPHI', v: 0.87, e: 0.225, txt: '0.87 ± 0.23', tone: 'plain' }]" />

<div class="defn" style="margin-top:14px"><h4><LaTeX formula="C_{TN}" />: transverse–normal correlation</h4>
<p>from <LaTeX formula="C_{nr}+C_{rn}" />, with the angular dependence divided out</p>
<p>needs a relative phase between <LaTeX formula="v" /> and <LaTeX formula="a" />. Standard Model: close to 0</p></div>

<Tracks :lo="-0.4" :hi="0.4" :ticks="[-0.2, 0, 0.2]" label-width="150px" value-width="104px"
  :refs="[0.013]"
  :rows="[{ f: 'C_{TN}', sub: 'ALEPH', v: 0.08, e: 0.14, txt: '0.08 ± 0.14', tone: 'plain' }]" />

<p class="note" style="white-space:nowrap">ALEPH, DELPHI: two of the four LEP experiments. Grey tick: Standard Model.<br><b>The only measurements of these correlations for <LaTeX formula="\tau" /> pairs at the <LaTeX formula="Z" />.</b></p>

</div>
</div>

<div class="src">ALEPH, Phys. Lett. B 405 (1997) 191 · DELPHI, Phys. Lett. B 404 (1997) 194 · proposal: Bernabéu, Rius, Pich, Phys. Lett. B 257 (1991) 219</div>

<!--
The obstacle is the neutrinos. Every tau decay contains at least one neutrino, and the decays to electrons and muons contain two. So in each event there are between two and four neutrinos. They interact so weakly that the detector does not see them at all.

What the neutrinos take away is the direction of each tau. At an electron-positron collider we do know the tau energy: it is half of the collision energy. What we do not know is where it was going. For decays to hadrons it is known up to a cone around the visible particles, and that is not enough for the angles we need. And without the direction there is no rest frame, the axes k, r and n are not defined, and the cosines of the previous slide cannot be computed.

[click] The LEP experiments knew this, and their answer was to go around the problem. They did not try to reconstruct the neutrinos. Instead they looked for an observable that can be built from the visible particles alone and is still sensitive to the spin correlations. There is one: the angle between the two decay planes.

[click] On the right is what came out, in 1997. Two quantities. C T T is the strength of the transverse spin correlation: it is the difference of C n n and C r r with the angular dependence divided out, and in the Standard Model it is fixed by the couplings of the Z to the tau, the axial against the vector one. It is 0.99, because the tau couples almost purely axially. C T N is the correlation between the transverse and the normal components. It needs a relative phase between the two couplings, and in the Standard Model it is close to zero; a clear non-zero value would be a sign of something new. ALEPH and DELPHI were two of the four experiments at LEP; DELPHI is the one whose data we use. ALEPH measured C T T with a precision of 0.14, and DELPHI with 0.23. ALEPH also measured C T N. The grey tick is the Standard Model.

But going around the neutrinos has a price. That observable is sensitive to only two combinations of the nine correlations: C T T, which is the difference of the two transverse diagonal elements, and C T N. Two numbers out of nine. With two numbers one cannot reconstruct the state, and one cannot say anything about entanglement.

And this is where it stayed. These are the only two measurements of the transverse spin correlations of tau pairs at the Z, and it stayed so for almost thirty years.

[click] To get the full matrix there is no way around: one has to reconstruct the neutrinos. That is what the rest of this talk is about.
-->

<style>
.defn h4 { margin:0 0 3px; font-size:17px; font-weight:700; white-space:nowrap; color:var(--model-accent); }
.defn { margin-bottom:8px; }
.defn p { margin:0; font-size:13.8px; line-height:1.55; white-space:nowrap; color:var(--model-fg); }
.cols ul > li { font-size:18.5px; margin-bottom:11px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.4px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
</style>
