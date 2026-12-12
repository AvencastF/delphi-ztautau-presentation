---
layout: model
clicks: 3
---

# The neutrinos are not detected

::stage::

<div class="cols top" style="--cols: minmax(0, 1fr) minmax(0, 1.12fr); gap: 28px; height:auto">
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

</v-clicks>

</div>
<div v-click="2">

<div class="have">
<div class="grid9"><i class="tt"><LaTeX formula="C_{nn}" /></i><i class="tn"><LaTeX formula="C_{nr}" /></i><i class=""><LaTeX formula="C_{nk}" /></i><i class="tn"><LaTeX formula="C_{rn}" /></i><i class="tt"><LaTeX formula="C_{rr}" /></i><i class=""><LaTeX formula="C_{rk}" /></i><i class=""><LaTeX formula="C_{kn}" /></i><i class=""><LaTeX formula="C_{kr}" /></i><i class=""><LaTeX formula="C_{kk}" /></i></div>
<div class="leg">
<p><b class="tt">■</b> <LaTeX formula="C_{TT}\propto C_{nn}-C_{rr}" /> <span class="tag">P-even</span></p>
<p class="sub">axial against vector <LaTeX formula="Z" /> coupling; Standard Model: 0.99</p>
<p><b class="tn">■</b> <LaTeX formula="C_{TN}\propto C_{nr}+C_{rn}" /> <span class="tag">P-odd, T-odd</span></p>
<p class="sub">phase between the two couplings; Standard Model: ≈ 0</p>
<p><b class="no">■</b> five other correlations: never measured</p>
</div>
</div>

<Tracks :lo="0.5" :hi="1.4" :ticks="[0.6, 0.8, 1.0, 1.2]" label-width="120px" value-width="104px"
  :refs="[0.968, 0.968]"
  :rows="[{ f: 'C_{TT}', sub: 'ALEPH 1997', v: 1.06, e: 0.14, txt: '1.06 ± 0.14', tone: 'plain' }, { f: 'C_{TT}', sub: 'DELPHI 1997', v: 0.87, e: 0.225, txt: '0.87 ± 0.23', tone: 'plain' }]" />

<Tracks :lo="-0.4" :hi="0.4" :ticks="[-0.2, 0, 0.2]" label-width="120px" value-width="104px"
  :refs="[0.013]"
  :rows="[{ f: 'C_{TN}', sub: 'ALEPH 1997', v: 0.08, e: 0.14, txt: '0.08 ± 0.14', tone: 'plain' }]" />

</div>
</div>

<div class="bott" v-click="3"><b>No full spin density matrix of <LaTeX formula="\tau" /> pairs has been measured.</b><br>The bottleneck is the neutrinos: they have to be reconstructed.</div>

<div class="src">ALEPH, Phys. Lett. B 405 (1997) 191 · DELPHI, Phys. Lett. B 404 (1997) 194 · proposal: Bernabéu, Rius, Pich, Phys. Lett. B 257 (1991) 219</div>

<!--
The obstacle is the neutrinos. Every tau decay contains at least one neutrino, and the decays to electrons and muons contain two. So in each event there are between two and four neutrinos. They interact so weakly that the detector does not see them at all.

What the neutrinos take away is the direction of each tau. At an electron-positron collider we do know the tau energy: it is half of the collision energy. What we do not know is where it was going. For decays to hadrons it is known up to a cone around the visible particles, and that is not enough for the angles we need. And without the direction there is no rest frame, the axes k, r and n are not defined, and the cosines of the previous slide cannot be computed.

[click] The LEP experiments knew this, and their answer was to go around the problem. They did not try to reconstruct the neutrinos. Instead they looked for an observable that can be built from the visible particles alone and is still sensitive to the spin correlations. There is one: the angle between the two decay planes.

[click] On the right is what came out, in 1997. Two quantities. C T T is the strength of the transverse spin correlation: it is the difference of C n n and C r r with the angular dependence divided out, and in the Standard Model it is fixed by the couplings of the Z to the tau, the axial against the vector one. It is 0.99, because the tau couples almost purely axially. C T N is the correlation between the transverse and the normal components. It is odd under parity and under time reversal, it needs a relative phase between the two couplings, and in the Standard Model it is close to zero. In the small matrix you see which elements these two touch: four of the nine, in two combinations. The other five have never been measured. ALEPH and DELPHI were two of the four experiments at LEP; DELPHI is the one whose data we use. ALEPH measured C T T with a precision of 0.14, and DELPHI with 0.23. ALEPH also measured C T N. The grey tick is the Standard Model.

But going around the neutrinos has a price. That observable is sensitive to only two combinations of the nine correlations: C T T, which is the difference of the two transverse diagonal elements, and C T N. Two numbers out of nine. With two numbers one cannot reconstruct the state, and one cannot say anything about entanglement.

And this is where it stayed. These are the only two measurements of the transverse spin correlations of tau pairs at the Z, and it stayed so for almost thirty years.

[click] To get the full matrix there is no way around: one has to reconstruct the neutrinos. That is what the rest of this talk is about.
-->

<style>
.have { display:grid; grid-template-columns:120px minmax(0, 1fr); gap:16px; align-items:center; margin-bottom:8px; }
.grid9 { display:grid; grid-template-columns:repeat(3, 1fr); gap:4px; }
.grid9 i { display:flex; align-items:center; justify-content:center; height:38px; border-radius:5px; font-style:normal; font-size:13px; color:var(--model-muted); background:color-mix(in srgb, var(--model-muted) 10%, transparent); border:1px dashed color-mix(in srgb, var(--model-muted) 45%, transparent); }
.grid9 i.tt { color:#fff; background:var(--task-cls); border:0; } .grid9 i.tn { color:#fff; background:var(--model-accent); border:0; }
.leg p { margin:0; font-size:15px; line-height:1.5; white-space:nowrap; color:var(--model-fg); }
.leg p.sub { margin:0 0 4px 19px; font-size:12.6px; color:var(--model-muted); }
.leg b.tt { color:var(--task-cls); } .leg b.tn { color:var(--model-accent); } .leg b.no { color:color-mix(in srgb, var(--model-muted) 45%, transparent); }
.tag { margin-left:6px; padding:1px 7px; border-radius:9px; font-size:11px; font-weight:700; letter-spacing:.03em; color:var(--model-accent); border:1px solid var(--model-accent); }
.bott { margin-top:16px; padding:11px 16px; font-size:18px; line-height:1.4; white-space:nowrap; color:var(--model-fg); background:var(--model-panel); border-left:3px solid var(--model-accent); }
.bott b { color:var(--model-accent); }
.defn h4 { margin:0 0 3px; font-size:17px; font-weight:700; white-space:nowrap; color:var(--model-accent); }
.defn { margin-bottom:8px; }
.defn p { margin:0; font-size:13.8px; line-height:1.55; white-space:nowrap; color:var(--model-fg); }
.cols ul > li { font-size:18.5px; margin-bottom:11px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.4px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
</style>
