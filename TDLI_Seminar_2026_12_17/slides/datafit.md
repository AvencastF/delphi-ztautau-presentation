---
layout: model
---

# Validation: post-fit distributions in data

::stage::

<div class="cols" style="--cols: 1.62fr 1fr; gap: 26px">
<ObservablePanels />
<div>

- **Nine panels: <LaTeX formula="\cos\theta^+_i\cos\theta^-_j" />**
  - mean proportional to <LaTeX formula="C_{ij}" />
  - points: data; line: post-fit prediction
- **Lower strips: asymmetry**
  - <LaTeX formula="(N_+-N_-)/(N_++N_-)" /> in bins of <LaTeX formula="|\cos\theta^+_i\cos\theta^-_j|" />
  - <LaTeX formula="C_{rr}" /> panel: 3% overall, 14% in the tails

<div class="gof"><b><LaTeX formula="p=0.78" /></b><div><strong>Goodness of fit</strong><span><LaTeX formula="\chi^2=2556" /> for about 2600 bins</span><span><LaTeX formula="p" />-value from pseudo-experiments</span></div></div>

<p class="note" style="white-space:nowrap">Sum of the 16 classes; the fit uses them separately.</p>

</div>
</div>

<!--
This is what the data look like. Nine panels, one for each element of the correlation matrix. In each, the quantity on the horizontal axis is the product of two cosines: the cosine of the decay angle of the tau plus with respect to axis i, times the same for the tau minus with respect to axis j. The mean of that product is proportional to C i j.

So a correlation shows up as a tilt of the distribution between negative and positive values. In the distribution itself you cannot see it. So below each panel I show the difference between the right half and the left half, divided by their sum, as a function of the absolute value. Look at the centre panel, r with r: about three per cent more events on the right half than on the left overall, and fourteen per cent in the tails. That tilt is what carries C r r. The raw tilt also contains the detector acceptance, which is one more reason why the numbers come from a fit with simulated templates and not from these panels directly. The effect is subtle. With an analysing power well below one after reconstruction, even a correlation of one moves the mean only a little. That is why this needs tens of thousands of events and a fit.

The points are the data. The histogram is the fit. The lower panels show the ratio: the description is good within a few per cent everywhere.

For display, the sixteen decay classes are added. The fit uses the classes separately; the four years are fitted together, with only the pi0 scale factors determined per year.
-->

<style>
.gof { display:flex; align-items:center; gap:16px; margin:14px 0 10px; padding:11px 16px; background:color-mix(in srgb, var(--model-accent) 9%, transparent); border-left:3px solid var(--model-accent); }
.gof > b { font-size:30px; font-weight:700; color:var(--model-accent); white-space:nowrap; }
.gof strong { display:block; font-size:16.5px; color:var(--ink); white-space:nowrap; }
.gof div > span { display:block; font-size:13.4px; line-height:1.45; color:var(--model-fg); white-space:nowrap; }
.cols ul > li { font-size:17px; margin-bottom:9px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:14.6px; line-height:1.55; margin-bottom:0; white-space:nowrap; }
</style>
