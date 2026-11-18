---
class: st pres
---

# Why they fail and what they are: all fail the SKELANA selection flag; charged-like are often conversion daughters, neutral-like are HCAL clusters in data, HPC in MC

<div class="st-sub"><span class="tag data">data</span> <span class="tag sim">sim</span> census sample as on the previous slide · none fails on track, charge or momentum validity</div>

<div class="st-cols st-cols-2">
<table class="sm num first-nw">
<thead><tr><th>Failure condition (fraction)</th><th>Data</th><th>MC</th></tr></thead>
<tbody>
<tr><td colspan="3" style="color:var(--fg-1)">charged-like (data 2,660, MC 1,911 particles)</td></tr>
<tr><td>flag bit 1, rejected by selection</td><td>0.61</td><td>0.58</td></tr>
<tr><td>flag bit 32, locked vertex</td><td>0.54</td><td>0.61</td></tr>
<tr><td>SelectionWord bit 6</td><td>0.54</td><td>0.52</td></tr>
<tr><td>SelectionWord bit 7</td><td>0.40</td><td>0.37</td></tr>
<tr><td colspan="3" style="color:var(--fg-1)">neutral-like (data 3,697, MC 1,667 particles)</td></tr>
<tr><td>flag bit 1, rejected by selection</td><td>0.64</td><td>0.30</td></tr>
<tr><td>SelectionWord bit 6 (HCAL energy or noise)</td><td>0.51</td><td>0.12</td></tr>
<tr><td>flag bit 32, locked vertex</td><td>0.39</td><td>0.76</td></tr>
</tbody>
</table>
<table class="sm num first-nw">
<thead><tr><th>What they are</th><th>Data</th><th>MC</th></tr></thead>
<tbody>
<tr><td>Charged-like: conversion daughters</td><td>46 %</td><td>48 %</td></tr>
<tr><td>Charged-like: median <LaTeX formula="|d_0|" /> [mm]</td><td>55</td><td>44</td></tr>
<tr><td>Neutral-like: median energy [GeV]</td><td>0.42</td><td>1.17</td></tr>
<tr><td>Neutral-like, HCAL origin (particles)</td><td>1,900</td><td>204</td></tr>
<tr><td>Neutral-like, HPC origin (particles)</td><td>1,732</td><td>1,425</td></tr>
<tr><td>Neutral-like within 10 deg of a track</td><td>44 %</td><td>77 %</td></tr>
</tbody>
</table>
</div>

<div class="co warn" style="margin-top:8px"><b>Reading</b>In data the neutral-like excess is mostly soft HCAL clusters with SelectionWord bit 6. Whether they are the HCAL noise of slides 23–28 is not tested.</div>

<div class="st-source">Source: variants/out_nonaccepted/N2_failure_conditions.csv, N3_what_they_are.csv (frac_conversion_daughter, d0bs_q50, energy_q50, frac_within_10deg_of_accepted_track), N3_calorimeter_origin_{data,Z_tautau}.csv.</div>
