---
layout: model
---

# The nine correlation observables in data

::subtitle::

Products of the two decay-angle cosines, one panel per element of <LaTeX formula="C" /> · points: data, line: fit

::stage::

<div class="cols" style="--cols: 1.62fr 1fr; gap: 26px">
<ObservablePanels />
<div>

- **Each panel**: <LaTeX formula="\cos\theta^+_i\cos\theta^-_j" />
  - its mean is proportional to <LaTeX formula="C_{ij}" />
- **A correlation tilts the panel** towards positive or negative values
  - too small to see in the distribution itself
- **Lower strips**: right minus left, over the sum
  - the tilt of <LaTeX formula="\cos\theta_r^+\cos\theta_r^-" />: 3% overall, 14% in the tails
  - the fit follows the data in all nine

<p class="note">All decay classes and years together; the fit uses them separately.</p>

</div>
</div>

<!--
This is what the data look like. Nine panels, one for each element of the correlation matrix. In each, the quantity on the horizontal axis is the product of two cosines: the cosine of the decay angle of the tau plus with respect to axis i, times the same for the tau minus with respect to axis j. The mean of that product is proportional to C i j.

So a correlation shows up as a tilt of the distribution between negative and positive values. In the distribution itself you cannot see it. So below each panel I show the difference between the right half and the left half, divided by their sum, as a function of the absolute value. Look at the centre panel, r with r: about three per cent more events on the right half than on the left overall, and fourteen per cent in the tails. That tilt is what carries C r r. The raw tilt also contains the detector acceptance, which is one more reason why the numbers come from a fit with simulated templates and not from these panels directly. The effect is subtle. With an analysing power well below one after reconstruction, even a correlation of one moves the mean only a little. That is why this needs tens of thousands of events and a fit.

The points are the data. The histogram is the fit. The lower panels show the ratio: the description is good within a few per cent everywhere.

For display, all decay classes and all years are added. The fit uses them separately.
-->
