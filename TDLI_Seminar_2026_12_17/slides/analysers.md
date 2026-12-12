---
layout: model
clicks: 4
---

# <LaTeX formula="\tau" /> decays: the spin analyser

::stage::

<div class="cols top" style="--cols: minmax(0, 1.12fr) minmax(0, 1fr); gap: 26px">
<div>
<SpinAnalyser :step="$clicks" />
<div class="fm"><div class="eq an"><LaTeX block formula="\frac{1}{\Gamma}\frac{d\Gamma}{d\cos\theta}=\frac12\big(1+\kappa\cos\theta\big)" /></div>
<p class="note def"><LaTeX formula="\theta" />: angle between the <LaTeX formula="\tau" /> spin and <LaTeX formula="\mathbf h" /><br><LaTeX formula="\kappa" />: analysing power, 0 to 1</p></div>
</div>
<div>

- **The analyser <LaTeX formula="\mathbf h" /> of each decay**

<div class="tab">
<b>Decay</b><b>Share</b><b>Analyser</b><b><LaTeX formula="\kappa" /></b>
<span v-click="1"><LaTeX formula="\pi\nu" /></span><span v-click="1">11%</span><span v-click="1">the <LaTeX formula="\pi" /> direction</span><span v-click="1" class="k">1</span>
<span v-click="2" class="rho"><LaTeX formula="\rho\nu\to\pi\pi^0\nu" /></span><span v-click="2" class="rho">25%</span><span v-click="2" class="rho">the <LaTeX formula="\rho" /> direction</span><span v-click="2" class="k lo rho">0.46</span>
<span v-click="2" class="rho nb"></span><span v-click="2" class="rho nb"></span><span v-click="2" class="rho nb"><LaTeX formula="\mathbf h\propto2(q\!\cdot\!N)\,\mathbf q-q^2\,\mathbf N" /></span><span v-click="2" class="k rho nb">1</span>
<span v-click="2" class="rho"></span><span v-click="2" class="rho"></span><span v-click="2" class="rho fn"><LaTeX formula="q=p_\pi-p_{\pi^0}" />, <LaTeX formula="N=p_\nu" /><br>in the <LaTeX formula="\tau" /> rest frame, normalised to 1<br><a href="https://doi.org/10.1016/0370-2693(93)90101-M">Davier et al., PLB 306 (1993) 411</a></span><span v-click="2" class="rho"></span>
<span v-click="3"><LaTeX formula="e\nu\nu,\ \mu\nu\nu" /></span><span v-click="3">35%</span><span v-click="3">the lepton direction</span><span v-click="3" class="k lo">0.33</span>
</div>

<div v-click="4">

- **The fit uses <LaTeX formula="\mathbf h^+" /> and <LaTeX formula="\mathbf h^-" /> of every event**
  - <LaTeX formula="\cos\theta^\pm_i=\mathbf h^\pm\!\cdot\hat{\mathbf e}_i" />, on the axes <LaTeX formula="n,\ r,\ k" />
  - <LaTeX formula="\rho" />: needs the <LaTeX formula="\pi^0" /> and the neutrino
  - all: need the <LaTeX formula="\tau" /> rest frame

</div>
</div>
</div>

<!--
How does one measure the spin of a particle that lives for three tenths of a picosecond? One cannot put it in a magnetic field. But the tau decays through the weak interaction, and the weak interaction violates parity. So the decay products are not emitted isotropically with respect to the spin.

Take the simplest decay, tau minus to a pion and a neutrino, drawn on the left in the rest frame of the tau, with the tau spin pointing up. The pion has no spin, so the neutrino must carry the spin of the tau. The neutrino is left-handed: its spin points against its motion. So the neutrino has to fly down, against the tau spin, and the pion flies up, along the tau spin. For the tau plus the direction is reversed.

This is not all or nothing: it is a distribution, one plus kappa times the cosine of the angle between the spin and the direction we use, which I call the analyser h. Kappa is the analysing power. The plot shows the distribution: a flat line would mean no spin information; the steeper the line, the more one decay tells about the spin.

[click] For the pion decay the analyser is the pion direction and kappa is one, the maximum.

[click] The most frequent decay is to a rho and a neutrino, a quarter of all tau decays; the rho decays to a charged and a neutral pion. If we use only the direction of the rho, kappa is 0.46: the rho has spin one, and its own polarisation dilutes the information. But the information is not lost. It sits in how the rho decays. With the momenta of the two pions and of the neutrino one can build this vector, from Davier and collaborators, 1993, and it has the full analysing power again: kappa is one. Statistically an event counts with kappa squared, so this is a factor of almost five in information for a quarter of the decays. It needs the neutral pion and the neutrino: this is where the reconstruction matters, and it comes back when I show where our precision comes from.

[click] For the decays to an electron or a muon there are two neutrinos, and the charged lepton keeps a third of the information on average.

[click] These vectors are what goes into the fit. For every event we compute h plus and h minus, and their components along the three axes are the cosines of the previous formula. Note what is needed: for the rho, the neutral pion and the neutrino; for all of them, the rest frame of the tau. And we do not have it, because of the neutrinos. I come back to this.
-->

<style>
.fm { display:grid; grid-template-columns:auto 1fr; gap:16px; align-items:center; margin-top:10px; }
.eq.an { margin:0 !important; padding:5px 14px !important; font-size:15px !important; }
.note.def { margin:4px 0 0; font-size:13.5px; line-height:1.5; white-space:nowrap; }
.note.def a { color:var(--blue); font-style:italic; text-decoration:none; border-bottom:0; }
.cols ul > li { font-size:18.5px; margin-bottom:6px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.4px; line-height:1.6; margin-bottom:0; white-space:nowrap; }
.tab { display:grid; grid-template-columns:auto auto minmax(0, 1fr) auto; column-gap:0; margin:2px 0 10px; }
.tab > * { padding:7px 7px; border-bottom:1px solid var(--model-line); font-size:15.5px; white-space:nowrap; color:var(--model-fg); }
.tab > b { padding:0 7px 6px; font-size:11.5px; font-weight:700; letter-spacing:.07em; text-transform:uppercase; color:var(--model-muted); border-bottom:2px solid var(--model-muted); }
.tab .k { font-weight:700; font-size:17px; color:var(--task-cls); text-align:right; }
.tab .k.lo { color:var(--model-accent); }
.tab .rho { background:color-mix(in srgb, var(--task-cls) 7%, transparent); }
.tab .rho.nb { border-bottom:0; padding-bottom:2px; }
.tab .fn { padding-top:0; font-size:12.5px; line-height:1.5; color:var(--model-muted); }
.tab .fn a { color:var(--blue); font-style:italic; text-decoration:none; border-bottom:0; }
</style>
