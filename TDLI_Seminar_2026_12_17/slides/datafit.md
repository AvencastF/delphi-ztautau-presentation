---
layout: model
---

# Validation: the fit in data

::stage::

<div class="cols" style="--cols: 1.62fr 1fr; gap: 26px">
<ObservablePanels />
<div>

- **Nine panels: <LaTeX formula="\cos\theta^+_i\cos\theta^-_j" />**
  - the mean of each is proportional to <LaTeX formula="C_{ij}" />
  - points: data; line: the fit
- **Lower strips: the asymmetry**
  - (right − left) / (right + left)
  - <LaTeX formula="C_{rr}" /> panel: 3% overall, 14% in the tails
- **<LaTeX formula="\chi^2=2556" /> for about 2600 bins**
  - goodness-of-fit probability 0.78
  - from pseudo-experiments

<p class="note" style="white-space:nowrap">All classes and years summed here; fitted separately.</p>

</div>
</div>

<!--
This is what the data look like. Nine panels, one for each element of the correlation matrix. In each, the quantity on the horizontal axis is the product of two cosines: the cosine of the decay angle of the tau plus with respect to axis i, times the same for the tau minus with respect to axis j. The mean of that product is proportional to C i j.

So a correlation shows up as a tilt of the distribution between negative and positive values. In the distribution itself you cannot see it. So below each panel I show the difference between the right half and the left half, divided by their sum, as a function of the absolute value. Look at the centre panel, r with r: about three per cent more events on the right half than on the left overall, and fourteen per cent in the tails. That tilt is what carries C r r. The raw tilt also contains the detector acceptance, which is one more reason why the numbers come from a fit with simulated templates and not from these panels directly. The effect is subtle. With an analysing power well below one after reconstruction, even a correlation of one moves the mean only a little. That is why this needs tens of thousands of events and a fit.

The points are the data. The histogram is the fit. The lower panels show the ratio: the description is good within a few per cent everywhere.

For display, all decay classes and all years are added. The fit uses them separately.
-->

<style>
.cols ul > li { font-size:17px; margin-bottom:9px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:14.6px; line-height:1.55; margin-bottom:0; white-space:nowrap; }
</style>
