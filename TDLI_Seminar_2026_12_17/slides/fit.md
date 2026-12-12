---
layout: model
clicks: 4
---

# The joint template fit, shape-only

::stage::

<ForwardFold :step="$clicks" />

<div class="tiles5" v-click="4">
<div><b>15</b><span>spin coefficients</span></div>
<div><b>16</b><span>decay classes</span></div>
<div><b>15 × 10</b><span>distributions × bins</span></div>
<div><b>16</b><span>neutrino candidates / event</span></div>
<div><b>28</b><span>nuisance parameters</span></div>
</div>

<div class="feat" v-click="4">
<p><b>Generator-level spin analysers</b> in the templates, instead of a fixed analysing power</p>
<p><b>Shape-only</b>: the yield of each region does not depend on the spin coefficients; only the angular shapes constrain them</p>
<p><b>Forward folding</b>: detector and reconstruction effects are in the templates; the data are not unfolded</p>
<p><b>Event-level covariance</b>: the 16 neutrino candidates of an event are treated as one event</p>
<p><b>Simultaneous</b>: spin coefficients, scale factors and systematic uncertainties, in signal and control regions</p>
</div>

<!--
Now everything is in place for the fit: the classes, the angles from the neutrino reconstruction, and the scale factors of the previous slide.

The question is: which spin state of the tau pair describes the data? We answer it by forward folding. We do not correct the data. We change the simulation until it looks like the data.

Start with a trial state: the fifteen coefficients, written as the reference values of the generator plus a shift.

[click] For that trial state every simulated event gets a weight. The weight is computed at generator level, with the true analyser vectors of the two taus, which the generator stores. The distribution is linear in the coefficients, so the weight is one plus the shift projected on that event.

[click] The reweighted events are then counted in the reconstructed bins: fifteen angular distributions, ten bins each, in the sixteen decay classes, plus the control regions. About 2600 bins. The bin an event falls into comes from the reconstruction: the classifier gives the class, the neutrino model gives the angles.

[click] The prediction is compared with the data by least squares. One covariance matrix covers all bins. It has to, because each event is drawn sixteen times by the neutrino model and fills several bins; the covariance counts it as one event. Then the shift is changed until the prediction fits.

[click] To summarise the fit. It is one joint fit: the fifteen spin coefficients, the calibration factors and the nuisance parameters are determined together, from the signal and the control regions. Sixteen decay classes, fifteen angular distributions with ten bins each, sixteen neutrino candidates per event.

Four features. The fit is shape-only: for every trial state the prediction of each region is rescaled to the same total, so the number of events in a region carries no information on the spin coefficients; only the shapes of the angular distributions do. That removes the dependence on the cross section, the luminosity and the selection efficiency. The templates use the generator-level spin analysers of each simulated event, not a fixed analysing power per channel; this alone is worth a factor 1.35 in data. The fit is a forward folding: resolution, misclassification and the neutrino reconstruction are contained in the templates, and the data are not unfolded. And the covariance is built at event level, so the sixteen neutrino candidates of one event count as one event.

As an example of the reweighting: for a shift of +0.10 in C_nn, a simulated decay whose analysers have a product of 0.30 along n gets the weight 1.025.
-->

<style>
.tiles5 { display:grid; grid-template-columns:repeat(5, minmax(0, 1fr)); gap:12px; margin-top:18px; }
.tiles5 > div { padding:8px 10px 9px; border-radius:8px; background:var(--model-panel); text-align:center; }
.tiles5 b { display:block; font-size:27px; line-height:1.1; font-weight:700; letter-spacing:-.02em; color:var(--task-cls); white-space:nowrap; }
.tiles5 span { display:block; margin-top:2px; font-size:12px; color:var(--model-fg); white-space:nowrap; }
.feat { margin-top:12px; padding:8px 16px; background:var(--model-panel); border-left:3px solid var(--model-accent); }
.feat p { margin:0; font-size:14px; line-height:1.52; color:var(--model-fg); white-space:nowrap; }
.feat b { color:var(--model-accent); }
</style>
