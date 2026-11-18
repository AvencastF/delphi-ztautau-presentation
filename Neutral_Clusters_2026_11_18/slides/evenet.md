---
class: st pres
---

# EveNet sees three different neutral lists: filtered tokens, unfiltered globals, and derived globals

<div class="st-sub"><span class="tag ml">ml</span> code read in EveNet-Align (Ztautau-dev), 17 November · no ML test has been run with a changed neutral list</div>

<table class="sm">
<thead><tr><th>EveNet input</th><th>Code</th><th>Neutrals used</th></tr></thead>
<tbody>
<tr><td>Per-object tokens</td><td><span class="id">convert.py:206-245, filter 421-441; converter.yaml:53-59</span></td><td>all MAIN particles with valid kinematics; a neutral below 1 GeV kept only with an EM shower (decision of 15 October). HCAL-only neutrals above 1 GeV are tokens</td></tr>
<tr class="hl"><td>Globals <span class="id">evis</span>, <span class="id">pt</span>, <span class="id">visible_tautau_mass</span></td><td><span class="id">converter.yaml:256-264</span></td><td>read from the skim: all neutrals, without the converter's filter</td></tr>
<tr><td>Globals <span class="id">pmiss</span>, <span class="id">pmiss_t</span></td><td><span class="id">convert.py:243-245; features.py:468-480</span></td><td>the converter's filtered list</td></tr>
<tr><td>Per-leg cone globals (v4)</td><td><span class="id">converter.yaml</span></td><td>selected photons only</td></tr>
</tbody>
</table>

<div class="st-cols st-cols-2" style="margin-top:10px">
<div class="co warn"><b>What a test needs</b>A converter option reading the new list (today <span class="id">neutral_filter</span> accepts only <span class="id">require_emnc_below_gev</span>), globals computed from that list, reconversion and re-prediction.</div>
<div class="co warn"><b>Without retraining</b>Re-prediction with the existing model is a shifted-input response test, not a measurement of the new definition. Retraining starts from the pretrained checkpoint, without widening the 7-slot layout.</div>
</div>

<div class="st-source">Source: OBJECT_DEFINITION_PROPOSAL.md Sections 2, 7.8 and 8.4; guide entry of 17 November (neutral-selection variants, EveNet inputs).</div>
