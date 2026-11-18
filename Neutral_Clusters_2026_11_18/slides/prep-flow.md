---
class: st pres
---

# Preparing C for production: three stages; after object level only the objects exist, and the shower sums are a separate detector-level layer

<div class="st-sub"><span class="tag decision">owner decisions</span> 18 November · design; the implementation is local and uncommitted (slide 80)</div>

<div class="st-chain" style="grid-template-columns:1fr 2.6fr 1.3fr">
<div class="st-stage"><h3>1 · Run quality</h3>Good-run list (P1), independent of objects</div>
<div class="st-stage"><h3>2 · Object level</h3>tracks · photon quality · hemispheres and leads from tracks · rule C20<small>only objects remain</small></div>
<div class="st-stage"><h3>3 · Event level</h3>Event variables, cuts, ML inputs from objects</div>
</div>
<div class="st-chain" style="grid-template-columns:1fr">
<div class="st-stage future"><h3>Detector-level shower layer (separate, unchanged)</h3><LaTeX formula="E_{\rm rad}" />, cone sums, <LaTeX formula="E_{\rm ass}" />, PE veto, branching-paper <LaTeX formula="E_{\rm vis}" />; may include showers of non-objects</div>
</div>

<table class="sm" style="margin-top:6px">
<thead><tr><th>Written file</th><th>Content</th></tr></thead>
<tbody>
<tr><td>Object</td><td>accepted track (SelectionFlag 0) or neutral kept by C20; failed candidates (incl. codes 56–58) and Pi0ID-only neutrals kept</td></tr>
<tr><td><span class="id">particle_detector</span></td><td>the objects only; <span class="id">main_index</span> keeps the input MAIN position, so it has gaps</td></tr>
<tr><td>Dropped neutrals</td><td>counts and energy per hemisphere only</td></tr>
<tr><td>Metadata</td><td>format <span class="id">tau-analysis-selected-v2</span>; <span class="id">objects</span>: working point, neutral rule, <span class="id">particle_collection: object_level</span></td></tr>
</tbody>
</table>

<div class="st-source">Source: guide 2026-11-18 entries "one reduced object list", "shower sums unchanged", "written particle collection holds object-level objects only"; tau_analysis README (working tree) "The written file", "Detector-level shower layer".</div>
