---
layout: model
---

# The nine correlation observables in data

::subtitle::

Products of the two decay-angle cosines, one panel per element of <LaTeX formula="C" /> · points: data, histogram: fit

::stage::

<div class="cols" style="--cols: 1.62fr 1fr; gap: 26px">
<figure class="plot"><img src="/figures/summary_7_observables_correlations.png" alt="Data and fit for the nine correlation observables"></figure>
<div>

- **Each panel**: <LaTeX formula="\cos\theta^+_i\cos\theta^-_j" />
  - its mean is proportional to <LaTeX formula="C_{ij}" />
- **A correlation tilts the panel** towards positive or negative values
  - by a few per cent: too small to see by eye, which is why it takes a fit
- **Lower panels**: data over fit
  - within a few per cent everywhere

<p class="note">All decay classes and years together; the fit uses them separately.</p>

</div>
</div>

<!--
This is what the data look like. Nine panels, one for each element of the correlation matrix. In each, the quantity on the horizontal axis is the product of two cosines: the cosine of the decay angle of the tau plus with respect to axis i, times the same for the tau minus with respect to axis j. The mean of that product is proportional to C i j.

So a correlation shows up as a tilt of the distribution between negative and positive values. Look at the centre panel, r with r: there are about three per cent more events on the right half than on the left. That small difference is what carries C r r. The effect is subtle. With an analysing power well below one after reconstruction, even a correlation of one moves the mean only a little. That is why this needs tens of thousands of events and a fit.

The points are the data. The histogram is the fit. The lower panels show the ratio: the description is good within a few per cent everywhere.

For display, all decay classes and all years are added. The fit uses them separately.
-->
