---
class: st pres dense
---

# Photon codes 56, 57, 58: conversions behind the TPC whose HPC shower failed the profile cuts; owner: failed candidates, kept

<div class="st-sub"><span class="tag sel">sel</span> DELPHI 97-148 PROG-223 (longDST content, v1.05), p. 54; same entries in 97-146 and 97-147 · [S] stated, [I] inference · DSTANA Fortran not re-read</div>

<div class="st-cols st-cols-2">
<table class="sm">
<thead><tr><th>Code</th><th>Meaning [S]</th></tr></thead>
<tbody>
<tr><td>1 / 6 / 7 / 8</td><td>HPC photon: good / failed transverse / longitudinal / both</td></tr>
<tr><td>11 / 16 / 17 / 18</td><td>HPC with an OD shower track element: same pattern</td></tr>
<tr><td>53</td><td>converted behind the TPC: one OD track element linked to an HPC shower</td></tr>
<tr class="hl"><td>56 / 57 / 58</td><td>as 53, shower failed transverse / longitudinal / both profile cuts</td></tr>
<tr><td>61 / 66 / 67 / 68</td><td>part of a shower cluster: good / failed T / L / both</td></tr>
<tr><td>DELPHI 98-160 good list</td><td>1, 11, 21, 23, 24, 50, 51, 53, 61, 101; not 56–58</td></tr>
</tbody>
</table>
<div>
<div class="co warn"><b>Why the code tripped</b><span class="id">photon_quality.py:161-168</span> knows 56–58 neither as conversion nor as resolved-HPC codes, so the event lost its photon variables and skipped rule C. They had been marked "not observed" on 2,000 rows.</div>
<div class="co decision"><b>Owner</b>56, 57, 58 are failed photon candidates, kept, like the other profile-fail codes. In the implementation (local, uncommitted).</div>
<div class="co open"><b>Not done</b>DSTANA Fortran not re-read (automated access refused). Digit pattern: a reading of the table [I].</div>
</div>
</div>

<div class="st-source">Source: guide 2026-11-18 "photon codes 56, 57, 58 identified; owner decision"; tmp/neutral_cluster_refs_20261117/photon_codes/PHOTON_CODES_56_57_58.md (source table, 98-160 list).</div>
