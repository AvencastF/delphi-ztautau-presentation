"""Deck checks for Neutral_Clusters_2026_11_18. Run from the deck root:
    /Users/avencastmini/miniforge3/bin/python data/checks.py [word limit]

1. Numbers: key values shown on the slides are recomputed from the study CSV tables
   (tmp/visible_mass_20261117) and compared with the text that appears in the slide file.
   A failure prints the slide, the expected string and the table value.
2. Body word count per slide (limit 70 by default), with the exclusions of the EPE_Update_2026_11_17 checks
   (presenter notes, front matter, table cells, captions, sources, subtitles, tags, headings). Reported, not fatal:
   this deck is an internal note (README).
3. Leftover Unicode / ASCII math substitutes and em-dashes or arrows in the visible slide body.
"""
import re
import sys
from pathlib import Path

import pandas as pd

S = Path('/Users/avencastmini/ZtautauLEP/tmp/visible_mass_20261117')
D = Path(__file__).resolve().parent.parent
limit = int(sys.argv[1]) if len(sys.argv) > 1 else 70
fails = []


def slide(name):
    return (D / 'slides' / f'{name}.md').read_text()


def shows(name, text, value=None):
    """Assert that slide `name` contains `text`; `value` is the table value it was rounded from (for the report)."""
    if text not in slide(name):
        fails.append(f'{name}: expected "{text}" (table value {value})')


def fmt(x, n):
    return f'{x:.{n}f}'


def pm(r, e, n=3):
    return f'{r:.{n}f}\\pm{e:.{n}f}'


# ---------------------------------------------------------------- motivation
A = pd.read_json(S / 'out/A_summary.json')
shows('mvis', '\\chi^2 = 70.7/23', A.calib.chi2)
shows('mvis', '87.8 / 23', A.nocalib.chi2)
shows('mvis', '68.0 / 22', A.calib.shape)
r = pd.read_csv(S / 'out/A_ranges_calib.csv').set_index('range')
for rg in ['4-20', '20-40', '40-60', '60-75', '75-96']:
    shows('mvis', pm(r.loc[rg, 'ratio'], r.loc[rg, 'ratio_err']), rg)
    shows('mvis', f"{int(r.loc[rg, 'data']):,}", rg)
shows('mvis', pm(r.loc['>=96', 'ratio'], r.loc['>=96', 'ratio_err'], 2))

# ---------------------------------------------------------------- localisation
g = pd.read_csv(S / 'out/G_neutrals_status.csv').set_index('status')
for st, n in [('sel', 3), ('fail', 3), ('norec', 3), ('unknown', 3)]:
    shows('status', pm(g.loc[st, 'ratio'], g.loc[st, 'ratio_err'], n), st)
    shows('status', fmt(g.loc[st, 'data_per_evt'], 3), st)
    shows('status', fmt(g.loc[st, 'mc_per_evt'], 3), st)
gy = pd.read_csv(S / 'out/G_neutrals_status_year.csv')
for _, x in gy[gy.status != 'unknown'].iterrows():
    shows('status', pm(x.ratio, x.ratio_err), f'{x.status} {x.year}')
nr = pd.read_csv(S / 'out/G_nongam_rate.csv').set_index('split')
shows('nongam-class', '49.7 %', nr.loc['all', 'f_data'])
shows('nongam-class', '41.8 %', nr.loc['all', 'f_mc'])
shows('summary', '49.7 % vs 41.8 %', nr.loc['all', 'f_data'])
for k in ['all', 'year 1992', 'year 1993', 'year 1994', 'year 1995', 'barrel events', 'forward events']:
    shows('nongam-class', pm(nr.loc[k, 'ratio'], nr.loc[k, 'ratio_err']), k)
shows('nongam-class', pm(nr.loc['V0 Zll', 'ratio'], nr.loc['V0 Zll', 'ratio_err']))
ing = pd.read_csv(S / 'out/D_ingredient_chi2_calib.csv').set_index('var')
for v in ['m_cg', 'acol_deg', 'e_gam', 'n_gam', 'm_chg', 'm_cn', 'e_nongam', 'n_nongam', 'n_norec', 'n_rec_fail']:
    shows('ingredients', f"{ing.loc[v, 'chi2']:.1f} / {int(ing.loc[v, 'ndf'])}", v)
h = pd.read_csv(S / 'out/H_variants_calib.csv').set_index('variant')
for v in ['m_all', 'm_no_fail', 'm_no_norec', 'm_no_nongam', 'm_no_far', 'm_no_soft']:
    shows('rebuilt', f"<td>{h.loc[v, 'chi2']:.1f}</td>", v)
    shows('rebuilt', pm(h.loc[v, 'r 75-96'], h.loc[v, 'e 75-96']), v)

# ---------------------------------------------------------------- detector origin
t1 = pd.read_csv(S / 'origin/out/T1_rate_nongam_origin.csv').set_index('origin')
for o in t1.index:
    shows('origin-rates', pm(t1.loc[o, 'ratio'], t1.loc[o, 'ratio_err']), o)
    shows('origin-rates', f"+{t1.loc[o, 'excess_per_1000']:.0f}", o)
shows('origin-rates', '0.451', t1.loc['HCAL', 'data_per_evt'])
shows('origin-rates', '0.357', t1.loc['HCAL', 'mc_per_evt'])
ts = pd.read_csv(S / 'origin/out/T1_rate_status_origin.csv').set_index(['sgroup', 'origin'])
shows('origin-rates', pm(ts.loc[('fail', 'HPC'), 'ratio'], ts.loc[('fail', 'HPC'), 'ratio_err']))
shows('origin-rates', pm(ts.loc[('sel', 'HPC'), 'ratio'], ts.loc[('sel', 'HPC'), 'ratio_err']))
t3 = pd.read_csv(S / 'origin/out/T3_scale_vs_rate.csv').set_index('origin')
for o in t3.index:
    shows('origin-rates', f"{t3.loc[o, 'shape_chi2']:.0f} / {int(t3.loc[o, 'shape_ndf'])}", o)
t2 = pd.read_csv(S / 'origin/out/T2_rate_nongam_origin_nearest_any_track.csv')
hc = t2[t2.origin == 'HCAL'].set_index('nearbin')
for b in hc.index:
    shows('origin-angle', pm(hc.loc[b, 'ratio'], hc.loc[b, 'ratio_err'], 2), b)
shows('origin-angle', pm(hc.loc['[45, 180)', 'ratio'], hc.loc['[45, 180)', 'ratio_err'], 2))
la = pd.read_csv(S / 'origin/out/T2_lead_hpc_association.csv')
for hemi in (0, 1):
    shows('origin-angle', fmt(la[(la.hemi == hemi) & (la.year == 'all')].ratio.iloc[0], 3), f'lead assoc {hemi}')
t4 = pd.read_csv(S / 'origin/out/T4_data_runblocks.csv')
for i in (10, 11, 17):
    shows('origin-runblocks', pm(t4.HCAL_per_evt[i], t4.HCAL_err[i]), t4.block[i])
t5 = pd.read_csv(S / 'origin/out/T5_mass_variants.csv').set_index('variant')
shows('summary', '23.0 / 23', t5.loc['m_no_nongam', 'chi2'])
for v in ['m_all', 'm_no_nongam_HCAL', 'm_no_nongam_HPC', 'm_no_nongam']:
    shows('origin-mass', pm(t5.loc[v, 'r 75-96'], t5.loc[v, 'e 75-96']), v)
shows('origin-mass', f"{t5.loc['m_no_HPC', 'chi2']:.1f}", 'm_no_HPC')

# ---------------------------------------------------------------- muon pairs
m0 = pd.read_csv(S / 'noise/out/M0_cutflow.csv')
shows('mumu-selection', f"{int(m0.data.iloc[-1]):,}", 'final data')
shows('mumu-selection', f"{m0.Z_mumu_purity.iloc[-1]:.4f}", 'purity')
shows('mumu-selection', f"{m0['data/mc'].iloc[-1]:.3f}", 'data/mc')
m4 = pd.read_csv(S / 'noise/out/M4_prob_far_cluster.csv')
q = m4[(m4.far_deg == 20) & (m4.kind == 'HCAL') & (m4.year == 'all')].drop_duplicates().set_index('threshold_gev')
for thr in q.index:
    shows('mumu-prob', pm(100 * q.loc[thr, 'p_data'], 100 * q.loc[thr, 'p_data_err'], 2), thr)
shows('summary', f"{100 * q.loc[0.1, 'p_data']:.2f} % vs {100 * q.loc[0.1, 'p_mc']:.2f} %")
m2 = pd.read_csv(S / 'noise/out/M2_rate_population_kind.csv').set_index(['pop', 'kind'])
shows('mumu-density', pm(m2.loc[('far (>=45)', 'HCAL'), 'ratio'], m2.loc[('far (>=45)', 'HCAL'), 'ratio_err'], 0))
shows('mumu-density', pm(m2.loc[('intermediate (20-45)', 'HCAL'), 'ratio'],
                         m2.loc[('intermediate (20-45)', 'HCAL'), 'ratio_err'], 1))
m6 = pd.read_csv(S / 'noise/out/M6_transfer.csv')
m6 = m6[m6.year == 'all']
for kind, band, obs, pred in [('HCAL', '>=45', 2103, 2234), ('HCAL', '20-45', 1891, 604),
                              ('FEMC', '>=45', 713, 826), ('none', '>=45', 506, 511)]:
    d = m6[(m6.kind == kind) & (m6.band == band) & (m6['sample'] == 'data')].iloc[0]
    m = m6[(m6.kind == kind) & (m6.band == band) & (m6['sample'] == 'MC')].iloc[0]
    o, p = d.observed_tau - m.observed_tau, d.predicted_from_mumu - m.predicted_from_mumu
    if round(o) != obs or round(p) != pred:
        fails.append(f'transfer {kind} {band}: table gives {o:.1f} / {p:.1f}, brief {obs} / {pred}')
    shows('transfer', f'{round(o)}\\pm{round(d.observed_tau ** 0.5)}', f'{kind} {band}')
    shows('transfer', f'<td>{round(p)}</td>', f'{kind} {band}')
m7 = pd.read_csv(S / 'noise/out/M7_runblocks.csv')
shows('mumu-runblocks', pm(m7.far20_HCAL_per_evt[29], m7.err[29]), 'mumu 1994 last')
shows('mumu-runblocks', pm(m7.far20_HCAL_per_evt[35], m7.err[35]), 'tau 1994 last')

# ---------------------------------------------------------------- variants
v1 = pd.read_csv(S / 'variants/out/V1_selection_fractions.csv').set_index(['selection', 'sample'])
for s in ['N1', 'N2', 'N3', 'N4', 'N5', 'N6']:
    for smp in ['data', 'MC']:
        shows('variants-def', f"{100 * v1.loc[(s, smp), 'frac_neutrals_removed']:.1f} %", (s, smp))
v2 = pd.read_csv(S / 'variants/out/V2_summary_rate_all.csv').set_index('var')
for var in v2.index:
    for s in ['N0', 'N1', 'N2', 'N3', 'N4', 'N5', 'N6']:
        shows('variants-chi2', f'<td>{v2.loc[var, s]:.1f}</td>', (var, s))
shows('variants-evis', '86.6 / 21', v2.loc['evis', 'N0'])
mr = pd.read_csv(S / 'variants/out/V2_mvis_ranges.csv')
for s in ['N0', 'N2', 'N4', 'N5']:
    x = mr[(mr.selection == s) & (mr.range == '75-96')].iloc[0]
    shows('variants-mvis', pm(x.ratio, x.ratio_err), s)
v4 = pd.read_csv(S / 'variants/out/V4_classes.csv')
v4 = v4[v4['var'] == 'mvis']
for _, x in v4[v4.cls.isin(['emu', 'epi', 'pipi', 'erho', 'rhorho'])].iterrows():
    shows('variants-classes', f'<td>{x.chi2:.1f}</td>', (x.cls, x.selection))
zl = pd.read_csv(S / 'variants/out/V4_zll_by_neutral_content.csv').set_index(['cls', 'neutral_content'])
shows('zll', pm(zl.loc[('Zll', 'no non-photon neutral'), 'ratio'], zl.loc[('Zll', 'no non-photon neutral'), 'ratio_err'], 2))
shows('zll', pm(zl.loc[('tau classes', 'no non-photon neutral'), 'ratio'],
                zl.loc[('tau classes', 'no non-photon neutral'), 'ratio_err']))

# ---------------------------------------------------------------- signal cost
v3 = pd.read_csv(S / 'variants/out/V3_response.csv')
v3 = v3[v3['var'] == 'mvis'].set_index(['group', 'selection'])
for grp in ['all', 'K0L in tau decay', '>=2 pi0', 'no pi0, no K0L']:
    for s in ['N0', 'N2', 'N4', 'N5']:
        shows('response-event', f"{v3.loc[(grp, s), 'median_bias']:.2f}", (grp, s))
        shows('response-event', f"<td>{v3.loc[(grp, s), 'core_halfwidth']:.2f}</td>", (grp, s))
for grp in ['pair mu-pi', 'pair e-pi', 'pair rho-rho', 'pair mu-rho']:
    for s in ['N0', 'N4', 'N5']:
        shows('response-pairs', f"<td>{v3.loc[(grp, s), 'core_halfwidth']:.2f}</td>", (grp, s))
r1 = pd.read_csv(S / 'variants/out_rho/R1_fractions.csv')
rp = r1[(r1['mode'] == 'rho') & (r1.split == 'part')].set_index('value')
for p in ['0', '1', '2', '3+']:
    shows('rho-parts', f"{100 * rp.loc[p, 'fraction']:.1f} %", p)
shows('summary', f"{100 * rp.loc['0', 'fraction']:.1f} %")
r5 = pd.read_csv(S / 'variants/out_rho/R5_summary.csv')
r5 = r5[r5['mode'] == 'rho'].set_index(['part', 'selection'])
for p, txt in [('0', '-0.25'), ('3+', '-0.19')]:
    if f"{r5.loc[(p, 'N4'), 'dm_median_shift_vs_N0']:.2f}" != txt:
        fails.append(f'rho shift part {p}: table {r5.loc[(p, "N4"), "dm_median_shift_vs_N0"]:.3f}')
    shows('rho-response', txt, p)
shows('rho-response', '+0.21', r5.loc[('0', 'N4'), 'low_tail_change'])
r2 = pd.read_csv(S / 'variants/out_rho/R2_response.csv')
r2 = r2[r2['mode'] == 'rho'].set_index(['part', 'selection'])
for p in ['0', '1', '2', '3+']:
    for s in ['N0', 'N4']:
        shows('rho-response', f"<td>{r2.loc[(p, s), 'dm_halfwidth']:.2f}</td>", (p, s))
        shows('rho-response', f"<td>{r2.loc[(p, s), 'frac_dm_lt_m0p2']:.2f}</td>", (p, s))
r3 = pd.read_csv(S / 'variants/out_rho/R3_hemi_mass_datamc.csv').set_index(['split', 'selection'])
for sp in ['part 0', 'part 1', 'part 2', 'part 3+', 'classic rho leg', 'classic pi leg', 'V0 rhorho (both hemispheres)']:
    for s in ['N0', 'N1', 'N4', 'N5']:
        shows('rho-hmass', f"<td>{r3.loc[(sp, s), 'chi2']:.1f}</td>", (sp, s))
if r3.loc[('classic rho leg', 'N0'), 'min_mc_bin'] != 0:
    fails.append('classic rho leg: expected a zero MC bin')
r4 = pd.read_csv(S / 'variants/out_rho/R4_dropped_object_truth.csv')
r4 = r4[(r4['mode'] == 'rho') & (r4.cone_deg == 3)].set_index(['part', 'neutral'])
for key in [('0', 'HCAL-only'), ('0', 'other non-photon'), ('0', 'failed HPC'), ('1', 'HCAL-only'),
            ('1', 'failed HPC'), ('2', 'HCAL-only'), ('2', 'failed HPC')]:
    shows('rho-dropped', f"{100 * r4.loc[key, 'frac_matched']:.0f} %", key)
    shows('rho-dropped', f"{100 * r4.loc[key, 'energy_frac_matched']:.0f} %", key)
fk = r4.loc[[k for k in r4.index if k[0] in ('0', '1', '2')], 'frac_fake'].max()
if fk >= 0.01:
    fails.append(f'rho-dropped: fake-match rate in parts 0-2 {fk:.4f} is not below 1 %')


# ---------------------------------------------------------------- cone scan (job 61500458, 2026-11-18)
C = S / 'variants/out_cone'
c1 = pd.read_csv(C / 'S1_signal_response.csv').set_index(['group', 'selection'])
c2 = pd.read_csv(C / 'S2_rho_polarimeter_proxy.csv').set_index(['group', 'selection'])
c4 = pd.read_csv(C / 'S4_datamc_chi2.csv')
c4r = c4[(c4.split == 'all') & c4.reselected].set_index(['var', 'selection'])
c4n = c4[(c4.split == 'all') & ~c4.reselected & (c4['var'] == 'evis')].set_index('selection')
c6 = pd.read_csv(C / 'S6_summary.csv').set_index('selection')
c0 = pd.read_csv(C / 'S0_membership.csv').set_index(['selection', 'sample'])
c5 = pd.read_csv(C / 'S5_noise_in_cone.csv').groupby('cone_deg')[['expected_data_minus_mc', 'measured_data_minus_mc']].mean()


def sg(x, n=3):
    """signed display as on the slides: negative values carry the minus sign inside LaTeX."""
    return f'{x:.{n}f}' if x < 0 else f'{x:.{n}f}'


# brief / guide numbers
for sel, sh in [('A', -0.236), ('B20', -0.032), ('C20', -0.032), ('B20_F', -0.143)]:
    if round(c6.loc[sel, 'rho0_shift'], 3) != sh:
        fails.append(f'cone rho0 shift {sel}: {c6.loc[sel, "rho0_shift"]:.4f} vs {sh}')
for sel, k in [('A', -6.8), ('B20', -0.1), ('C20', -3.4)]:
    if round(c6.loc[sel, 'k0l_e_shift'], 1) != k:
        fails.append(f'cone K0L {sel}: {c6.loc[sel, "k0l_e_shift"]:.3f} vs {k}')
if round(c4n.loc['A', 'chi2'], 1) != 198.6 or round(c4r.loc[('evis', 'A'), 'chi2'], 1) != 32.7:
    fails.append('cone evis A artefact numbers')
for sel in ['N0', 'A', 'A_F', 'B20', 'C20']:
    shows('variants-evis', f"{c4n.loc[sel, 'chi2']:.1f} / {int(c4n.loc[sel, 'ndf'])}", ('evis not reselected', sel))
    shows('variants-evis', f"{c4r.loc[('evis', sel), 'chi2']:.1f} / {int(c4r.loc[('evis', sel), 'ndf'])}", ('evis reselected', sel))
# rho response slides
for sel in ['A', 'B10', 'B20', 'C20']:
    for part in ['0', '1', '2', '3+']:
        shows('cone-rho-shift', sg(c1.loc[(f'rho part {part}', sel), 'dm_median_vs_N0']), (part, sel))
for sel in ['N0', 'A', 'B20', 'C20']:
    for part in ['0', '1', '2', '3+']:
        g = f'rho part {part}'
        shows('cone-rho-width', f"<td>{c1.loc[(g, sel), 'dm_halfwidth']:.3f}</td>", (g, sel))
        shows('cone-rho-lowtail', f"<td>{c1.loc[(g, sel), 'dm_low_tail']:.3f}</td>", (g, sel))
        shows('cone-rho-hightail', f"<td>{c1.loc[(g, sel), 'dm_high_tail']:.3f}</td>", (g, sel))
        for col in ['asym_bias', 'asym_halfwidth']:
            v = c2.loc[(g, sel), col]
            shows('cone-polarimeter', f'{abs(v):.3f}' if abs(v) >= 0.0005 else '0.000', (g, sel, col))
    shows('cone-rho-width', f"<td>{c1.loc[('rho all', sel), 'dm_halfwidth']:.3f}</td>", sel)
    shows('cone-other', f"<td>{c1.loc[('pi', sel), 'dm_high_tail']:.3f}</td>", ('pi', sel))
    shows('cone-other', f"{abs(c1.loc[('K0L hemispheres', sel), 'de_median']):.2f}", ('K0L', sel))
    shows('cone-other', f"<td>{c1.loc[('a1(pi 2pi0)', sel), 'dm_low_tail']:.3f}</td>", ('a1', sel))
# chi2 slides
for var in ['mvis', 'evis', 'pt']:
    for sel in ['N0', 'A', 'B20', 'C20']:
        shows('cone-chi2-event', f"<td>{c4r.loc[(var, sel), 'chi2']:.1f}</td>", (var, sel))
        if sel != 'A':
            shows('cone-compare', f"{c4r.loc[(var, sel), 'chi2']:.1f}", (var, sel))
hv = ['hemi mass part 0', 'hemi mass part 1', 'hemi mass part 2', 'hemi mass part 3+', 'hemi mass classic rho leg (0.5-1.04)',
      'hemi mass classic pi leg (0.1-1.6)', 'mvis V0 pirho', 'mvis V0 rhorho', 'mvis V0 pipi']
for var in hv:
    for sel in ['N0', 'A', 'B10', 'B20', 'B30', 'C20']:
        shows('cone-chi2-hemi', f"<td>{c4r.loc[(var, sel), 'chi2']:.1f}</td>", (var, sel))
if c4r.loc[('mvis V0 pipi', 'A'), 'min_mc_bin'] >= 0.5 or c4r.loc[('hemi mass classic rho leg (0.5-1.04)', 'N0'), 'min_mc_bin'] < 100:
    fails.append('cone min MC bin statements')
# membership, noise, failed, decision
for sel in ['A', 'B10', 'B20', 'B30', 'C20', 'B20_F']:
    shows('cone-membership', f"<td>{int(c0.loc[(sel, 'data'), 'leaving'])}</td>", sel)
    shows('cone-membership', f"{100 * c0.loc[(sel, 'data'), 'leaving_frac']:.2f} %", sel)
    shows('cone-membership', f"{100 * c0.loc[(sel, 'MC'), 'leaving_frac']:.2f} %", sel)
for cd in c5.index:
    shows('cone-noise', f"<td>{c5.loc[cd, 'measured_data_minus_mc']:.4f}</td>", cd)
    shows('cone-noise', f"<td>{c5.loc[cd, 'expected_data_minus_mc']:.4f}</td>", cd)
for sel in ['B20', 'B20_F', 'A', 'A_F']:
    shows('cone-failed', sg(c6.loc[sel, 'rho0_shift']), sel)
    shows('cone-failed', f"{c6.loc[sel, 'rho0_lowtail_change']:.3f}", sel)
    shows('cone-failed', f"{abs(c6.loc[sel, 'k0l_e_shift']):.2f}", sel)
    shows('cone-failed', f"<td>{c6.loc[sel, 'chi2_mvis']:.1f}</td>", sel)
    shows('cone-failed', f"<td>{c6.loc[sel, 'chi2_rho_leg']:.1f}</td>", sel)
PC = ['P1_rho0_shift_abs_le_0.05', 'P2_rho0_lowtail_change_le_0.05', 'P3_rho12_shift_abs_le_0.02_width_not_worse',
      'P4_pi_hightail_not_worse', 'P5_k0l_energy_shift_abs_le_1GeV', 'P6_mvis_chi2_le_N0', 'P7_evis_chi2_le_N0']
dec = slide('cone-decision')
rows = re.findall(r'<tr><td>P[1-6][^<]*.*?</tr>', dec)
for crit, row in zip([[PC[0]], [PC[1]], [PC[2]], [PC[3]], [PC[4]], [PC[5], PC[6]]], rows):
    cells = re.findall(r'<td>(pass|fail)</td>', row)
    for sel, cell in zip(['A', 'B10', 'B20', 'C20'], cells):
        ok = all(bool(c6.loc[sel, c]) for c in crit)
        if (cell == 'pass') != ok:
            fails.append(f'cone-decision {crit[0]} {sel}: slide {cell}, table {ok}')
passing = [s_ for s_ in c6.index if all(bool(c6.loc[s_, c]) for c in PC) and s_.startswith('B') and '_F' not in s_ and 'ax' not in s_]
if min(int(s_[1:]) for s_ in passing) != 20:
    fails.append(f'smallest B cone passing all proposed criteria: {passing}')


# ---------------------------------------------------------------- full run with B20 (jobs 61502662, 61502814)
F = S / 'fullrun/compare'
mem = pd.read_csv(F / 'membership.csv')
if mem.groupby(['year', 'process']).size().max() != 1 or set(mem.year.astype(str)) != {'1992', '1993', '1994', '1995'}:
    fails.append('membership.csv: expected one row per year and process, four years, no total row')
mg = mem.groupby('process')[['leaving', 'entering', 'leaving_sumw', 'entering_sumw']].sum()
if (mg.loc['data', 'leaving'], mg.loc['data', 'entering']) != (216, 65):
    fails.append(f"membership data leave/enter {mg.loc['data', 'leaving']}/{mg.loc['data', 'entering']} (brief 216/65)")
for proc, lv, en in [('Z_tautau', 36.5, 14.7), ('yy_qq', 109.5, 0.0), ('yy_ll', 10.8, 2.1), ('Z_qq', 9.0, 0.0),
                     ('Bhabha', 1.6, 3.7), ('Z_mumu', 0.6, 1.5)]:
    if (round(mg.loc[proc, 'leaving_sumw'], 1), round(mg.loc[proc, 'entering_sumw'], 1)) != (lv, en):
        fails.append(f'membership {proc}: {mg.loc[proc, "leaving_sumw"]:.2f}/{mg.loc[proc, "entering_sumw"]:.2f} vs {lv}/{en}')
    shows('fr-membership', f'<td>{lv:.1f}</td><td>{en:.1f}</td>', proc)
sel = pd.read_csv(F / 'selected_by_year_process.csv').groupby('process')[['n_old', 'n_new', 'sumw_old', 'sumw_new']].sum()
shows('fr-membership', f"{int(sel.loc['data', 'n_old']):,}", 'data old')
shows('fr-membership', f"{int(sel.loc['data', 'n_new']):,}", 'data new')
mc = sel.drop(index=['data', 'Z_ee'])
shows('fr-membership', f"{mc.sumw_old.sum():,.1f}", 'MC old'); shows('fr-membership', f"{mc.sumw_new.sum():,.1f}", 'MC new')
for proc in ['Z_tautau', 'yy_qq', 'yy_ll', 'Z_qq', 'Bhabha', 'Z_mumu']:
    shows('fr-membership', f"{sel.loc[proc, 'sumw_old']:,.1f}", (proc, 'old'))
    shows('fr-membership', f"{sel.loc[proc, 'sumw_new']:,.1f}", (proc, 'new'))
dr = pd.read_csv(F / 'dropped_neutrals.csv')
dg = dr.groupby('process')[['events', 'with_drop', 'dropped', 'dropped_energy_gev']].sum()
for proc in ['data', 'Z_tautau', 'Bhabha']:
    shows('fr-dropped', f"{int(dg.loc[proc, 'events']):,}", proc)
    shows('fr-dropped', f"{int(dg.loc[proc, 'with_drop']):,}", proc)
    shows('fr-dropped', f"{100 * dg.loc[proc, 'with_drop'] / dg.loc[proc, 'events']:.1f} %", proc)
    shows('fr-dropped', f"{dg.loc[proc, 'dropped'] / dg.loc[proc, 'events']:.3f}", proc)
    shows('fr-dropped', f"{dg.loc[proc, 'dropped_energy_gev'] / dg.loc[proc, 'dropped']:.2f}", proc)
for _, r in dr[dr.process.isin(['data', 'Z_tautau'])].iterrows():
    shows('fr-dropped', f"{100 * r.with_drop / r.events:.1f} %", (r.year, r.process))
ch = pd.read_csv(F / 'chi2_by_view_variable.csv')
av = ch[ch.view == 'all-years-baseline'].set_index('variable')
for v in ['visible_tautau_mass', 'prad_over_pbeam', 'exclusive_pair_code', 'erad_over_ebeam']:
    shows('fr-chi2', f"<td>{av.loc[v, 'chi2_old']:.1f}</td><td>{av.loc[v, 'chi2_new']:.1f}</td>", v)
for a, b in [('exclusive_hemi0_reason', 'exclusive_hemi1_reason'), ('leadtrack_hemi0_p', 'leadtrack_hemi1_p'),
             ('leadtrack_hemi0_p_over_pbeam', 'leadtrack_hemi1_p_over_pbeam'), ('leadtrack_hemi0_costheta', 'leadtrack_hemi1_costheta'),
             ('exclusive_hemi0_hadron_photon_mass', 'exclusive_hemi1_hadron_photon_mass'),
             ('exclusive_hemi0_nearby_diphoton_mass', 'exclusive_hemi1_nearby_diphoton_mass'),
             ('exclusive_hemi0_hcal_mean', 'exclusive_hemi1_hcal_mean'), ('exclusive_hemi0_hadron_source', 'exclusive_hemi1_hadron_source')]:
    shows('fr-chi2', f"<td>{av.loc[a, 'chi2_old']:.1f} / {av.loc[b, 'chi2_old']:.1f}</td><td>{av.loc[a, 'chi2_new']:.1f} / {av.loc[b, 'chi2_new']:.1f}</td>", a)
mv = ch[ch.variable == 'visible_tautau_mass'].set_index('view')
for v in mv.index:
    if v == 'exclusive-decay-baseline':
        continue
    shows('fr-views', f"<td>{mv.loc[v, 'chi2_old']:.1f}</td><td>{mv.loc[v, 'chi2_new']:.1f}</td>", v)
pv = ch[ch.variable == 'prad_over_pbeam'].set_index('view')
for y in ['1992', '1993', '1994', '1995']:
    shows('fr-plots-prad', f"{y} {pv.loc[f'all-years-baseline/year-{y}', 'chi2_old']:.1f} to {pv.loc[f'all-years-baseline/year-{y}', 'chi2_new']:.1f}", y)
shows('fr-plots-1993', f"{pv.loc['all-years-baseline/point-1993_89p4', 'chi2_old']:.1f} to {pv.loc['all-years-baseline/point-1993_89p4', 'chi2_new']:.1f}")
d = ch.dropna(subset=['delta'])
u = d[~d.view.isin(['exclusive-decay-baseline', 'all-years-baseline/point-1992_91p2', 'all-years-baseline/point-1994_91p2'])]
e = d[d.view == 'exclusive-decay-baseline'].set_index('variable'); a_ = d[d.view == 'all-years-baseline'].set_index('variable')
if not (e[['chi2_old', 'chi2_new']].sort_index() == a_[['chi2_old', 'chi2_new']].sort_index()).all().all():
    fails.append('exclusive-decay view is not a duplicate of the all-years view')
for frame, tag in [(d, 'all'), (u, 'unique')]:
    txt = f"<td>{len(frame)}</td><td>{int((frame.delta < -1).sum())}</td><td>{int((frame.delta > 1).sum())}</td><td><LaTeX formula=\"{frame.delta.sum():.1f}\" /></td>"
    shows('fr-global', txt, tag)
if (len(d), int((d.delta < -1).sum()), int((d.delta > 1).sum()), round(d.delta.sum())) != (280, 60, 58, -458):
    fails.append('global count does not reproduce the guide 60/58/-458')
# conclusions: today / B20 / C20 per rho part
for part in ['0', '1', '2', '3+']:
    g_ = f'rho part {part}'
    for col in ['dm_halfwidth', 'dm_low_tail', 'dm_high_tail']:
        shows('concl-rho', ' / '.join(f"{c1.loc[(g_, x), col]:.3f}" for x in ['N0', 'B20', 'C20']), (part, col))
    shows('concl-rho', ' / '.join(f"{c4r.loc[(f'hemi mass part {part}', x), 'chi2']:.1f}" for x in ['N0', 'B20', 'C20']), part)
    shows('concl-rho', sg(c1.loc[(g_, 'C20'), 'dm_median_vs_N0']), part)
shows('concl-remaining', f"34.3 to {c4r.loc[('mvis', 'C20_F'), 'chi2']:.1f}")
shows('concl-remaining', f"({c4r.loc[('hemi mass classic rho leg (0.5-1.04)', 'B20'), 'chi2']:.1f} under B20)")
shows('concl-remaining', f"{c4r.loc[('hemi mass classic rho leg (0.5-1.04)', 'C20'), 'chi2']:.1f} / 18")
shows('decision-c20', 'without_selected_photon'); shows('decision-c20', 'photon_record_or_cone')


# ---------------------------------------------------------------- cost-term pictures (job 61520034)
CP = S / 'variants/out_costplots'
chk = pd.read_csv(CP / 'check_plot_vs_tables.csv')
if not chk['agree_1e-6'].all() or chk.abs_diff.max() > 2e-15 or len(chk) != 132:
    fails.append(f'cost plots: plot-vs-table check {len(chk)} rows, max diff {chk.abs_diff.max():.2e}')
cv = pd.read_csv(CP / 'cost_gain_summary_values.csv').set_index('selection')
for sel in ['N0', 'B20', 'C20']:   # summary values equal the scan tables
    for col, ref in [('rho part 1 dm_halfwidth', c1.loc[('rho part 1', sel), 'dm_halfwidth']),
                     ('rho part 1 asym_bias', c2.loc[('rho part 1', sel), 'asym_bias']),
                     ('chi2 hemi mass part 1', c4r.loc[('hemi mass part 1', sel), 'chi2'])]:
        if abs(cv.loc[sel, col] - ref) > 1e-12:
            fails.append(f'cost summary {sel} {col}')
for sel in ['N0', 'B20', 'C20']:
    g1_ = ('rho part 1', sel)
    shows('cost-mass', f"<td>{c1.loc[g1_, 'dm_halfwidth']:.3f}</td>", sel)
    shows('cost-mass', f"<td>{c1.loc[g1_, 'dm_high_tail']:.3f}</td>", sel)
    shows('cost-mass', f"<td>{c1.loc[g1_, 'dm_low_tail']:.3f}</td>", sel)
    shows('cost-residual', f"{c1.loc[g1_, 'dm_low_tail']:.3f}", sel)
    shows('cost-residual', f"{c1.loc[g1_, 'dm_high_tail']:.3f}", sel)
    for part in ['0', '1', '2']:
        shows('cost-asym', f"<td>{abs(c2.loc[(f'rho part {part}', sel), 'asym_bias']):.3f}</td>", (part, sel))
    shows('cost-datamc', f"{c4r.loc[('hemi mass part 1', sel), 'chi2']:.1f} / 26", sel)
for sel in ['B20', 'C20']:
    shows('cost-mass', sg(c1.loc[('rho part 3+', sel), 'dm_median_vs_N0']), sel)
    shows('cost-k0l', f"{abs(c1.loc[('K0L hemispheres', sel), 'de_median_vs_N0']):.3f}", sel)
    shows('cost-k0l', f"{abs(c1.loc[('pi', sel), 'de_median_vs_N0']):.3f}", sel)
if any(abs(c1.loc[('rho part 0', 'B20'), k] - c1.loc[('rho part 0', 'C20'), k]) > 0 for k in ['dm_median', 'dm_halfwidth', 'dm_low_tail', 'dm_high_tail']):
    fails.append('part 0 not identical under B20 and C20')


# ---------------------------------------------------------------- preparing C for production (2026-11-18)
PC_ = ROOT_CODES = Path('/Users/avencastmini/ZtautauLEP/tmp/neutral_cluster_refs_20261117/photon_codes')
t1 = pd.read_csv(PC_ / 'T1_data_code_groups.csv').set_index('g')
for g in ['56', '57', '58', '53']:
    shows('prep-codes-data', f"<td>{t1.loc[g, 'E_med']:.2f}</td>", (g, 'E_med'))
    k_ = round(t1.loc[g, 'f_E_gt6'] * t1.loc[g, 'N'])   # count from the rounded fraction, then exact percentage
    shows('prep-codes-data', f"<td>{100 * k_ / t1.loc[g, 'N']:.1f} %" + (f" ({k_})</td>" if g != '53' else "</td>"), (g, 'gt6'))
    shows('prep-codes-data', f"<td>{100 * t1.loc[g, 'f_near_lt10']:.1f} %</td>", (g, 'near10'))
    shows('prep-codes-data', f"<td>{t1.loc[g, 'hpc_over_E_med']:.2f}</td>", (g, 'hpc/E'))
    shows('prep-codes-data', f"<td>{int(t1.loc[g, 'N']):,}</td>", (g, 'N'))
for g in ['56', '57', '53']:
    shows('prep-codes-data', f"<td>{100 * t1.loc[g, 'f_barrel']:.1f} %</td>", (g, 'barrel'))
t2 = pd.read_csv(PC_ / 'T2_rates_by_sample.csv').set_index('sample')
if (int(t2.loc['data', 'ev5658']), int(t2.loc['data', 'events'])) != (728, 64939):
    fails.append('photon codes: data 728 / 64,939')
shows('prep-codes-data', '728 of 64,939'); shows('prep-codes-data', f"{100 * t2.loc['data', 'ev_frac']:.2f} %")
shows('prep-audit', f"{100 * t2.loc['Z_mumu', 'ev_frac']:.1f} %")
for smp in ['data', 'Z_mumu']:
    ty = pd.read_csv(PC_ / f'T3_year_{smp}.csv')
    for _, r in ty.iterrows():
        shows('prep-codes-data', f"<td>{100 * r.ev_frac:.2f} %</td>", (smp, r.year))
SH = S / 'variants/out_showersums'
h1 = pd.read_csv(SH / 'H1_feasibility.csv').set_index('process')
for proc in ['data', 'Z_tautau']:
    for col, n in [('em_energy_charged_per_evt', 2), ('em_energy_kept_per_evt', 2), ('em_energy_other_per_evt', 2), ('dropped_energy_per_evt', 2)]:
        shows('prep-showers-own', f"<td>{h1.loc[proc, col]:.{n}f}</td>", (proc, col))
    shows('prep-showers-own', f"<td>{100 * h1.loc[proc, 'frac_dropped_energy_reachable_by_S1']:.1f} %</td>", proc)
shows('prep-showers-own', f"<td>{h1.loc['data', 'em_energy_dropped_per_evt']:.3f}</td>"); shows('prep-showers-own', f"<td>{h1.loc['Z_tautau', 'em_energy_dropped_per_evt']:.3f}</td>")
if (h1.loc['data', 'dropped_hpc_showers'], h1.loc['Z_tautau', 'dropped_hpc_showers'], h1.em_energy_shared_per_evt.abs().max()) != (1, 108, 0):
    fails.append('shower sums: dropped HPC showers or shared showers')
h2 = pd.read_csv(SH / 'H2_change_per_variable.csv').set_index(['variable', 'process'])
for v in ['E_rad/E_beam', 'evis_branch [GeV]']:
    for proc in ['data', 'Z_tautau']:
        shows('prep-showers-effect', f"{abs(h2.loc[(v, proc), 'mean_change_if_changed']):.{3 if 'E_rad' in v else 2}f}", (v, proc))
shows('prep-showers-effect', f"{100 * h2.loc[('E_rad/E_beam', 'data'), 'frac_changed']:.1f} %")
shows('prep-showers-effect', f"{100 * h2.loc[('evis_branch [GeV]', 'data'), 'frac_changed']:.1f} %")
shows('prep-showers-effect', f"{100 * h2.loc[('E_rad/E_beam', 'Bhabha'), 'frac_changed']:.1f} %")
shows('prep-showers-effect', f"{100 * h2.loc[('E_rad/E_beam', 'Z_mumu'), 'frac_changed']:.1f} %")
hc = pd.read_csv(SH / 'H2_datamc_chi2.csv').set_index(['variable', 'option'])
for v in hc.index.get_level_values(0).unique():
    shows('prep-showers-effect', f"<td>{hc.loc[(v, 'S0'), 'chi2']:.1f}</td><td>{hc.loc[(v, 'S1'), 'chi2']:.1f}</td>", v)
hm = pd.read_csv(SH / 'H4_membership.csv').set_index(['process', 'selection'])
for proc in hm.index.get_level_values(0).unique():
    for sel_ in ['B20', 'C20']:
        dig = 0 if proc == 'data' else 1
        shows('prep-membership', f"<td>{hm.loc[(proc, sel_), 'leaving']:.{dig}f}</td>", (proc, sel_))
        frac = 100 * hm.loc[(proc, sel_), 'leaving_frac']
        shows('prep-membership', f"{frac:.{2 if frac < 1 else 1}f} %", (proc, sel_))
hp = pd.read_csv(SH / 'H4_classic_purity_migration.csv').set_index(['selection', 'quantity'])
for q in ['P(classic rho | true rho)', 'P(true rho | classic rho)', 'P(classic pi | true pi)', 'P(true pi | classic pi)',
          'K0L hemispheres, selected photon no: classic pi', 'K0L hemispheres, selected photon yes: classic rho',
          'K0L hemispheres, selected photon yes: classic pi']:
    shows('prep-purity', '</td>'.join(f"<td>{hp.loc[(x, q), 'value']:.4f}" for x in ['N0', 'B20', 'C20']) + '</td>', q)


# ---------------------------------------------------------------- census of non-accepted MAIN particles (2026-11-18)
NA = S / 'variants/out_nonaccepted'
n1 = pd.read_csv(NA / 'N1_per_event_by_year.csv')
n4 = pd.read_csv(NA / 'N4_data_mc_ratio_by_year.csv').set_index(['year', 'kind'])
for y in [1992, 1993, 1994, 1995]:
    shows('prep-census-counts', '</td>'.join([f'<td>{y}'] + [f"<td>{n4.loc[(y, k), 'rate_ratio']:.2f}" for k in ['all', 'neutral-like', 'charged-like']]) + '</td>', y)
dsum = int(n1[(n1.process == 'data') & (n1.kind == 'all')].events.sum())
if dsum != 3761 or set(n1[n1.process == 'Z_tautau'].events) != {800}:
    fails.append(f'census sample sizes: data {dsum}')
for proc, kind, txt in [('data', 'all', None), ('Z_tautau', 'all', None), ('data', 'neutral-like', None), ('Z_tautau', 'neutral-like', None)]:
    q = n1[(n1.process == proc) & (n1.kind == kind)].per_event
    rng = f'{q.min():.2f}–{q.max():.2f}'
    shows('prep-census-counts', rng, (proc, kind))
n2 = pd.read_csv(NA / 'N2_failure_conditions.csv').set_index(['process', 'kind', 'condition'])
for kind, cond in [('charged-like', 'flag bit 1 (rejected by selection)'), ('charged-like', 'flag bit 32 (locked vertex)'),
                   ('charged-like', 'SelectionWord bit 6'), ('charged-like', 'SelectionWord bit 7'),
                   ('neutral-like', 'flag bit 1 (rejected by selection)'), ('neutral-like', 'SelectionWord bit 6'),
                   ('neutral-like', 'flag bit 32 (locked vertex)')]:
    shows('prep-census-what', f"<td>{n2.loc[('data', kind, cond), 'fraction']:.2f}</td><td>{n2.loc[('Z_tautau', kind, cond), 'fraction']:.2f}</td>", (kind, cond))
for proc, kind, n in [('data', 'charged-like', 2660), ('Z_tautau', 'charged-like', 1911), ('data', 'neutral-like', 3697), ('Z_tautau', 'neutral-like', 1667)]:
    if n2.loc[(proc, kind, 'VecpStatus 0'), 'particles'] != n:
        fails.append(f'census particle count {proc} {kind}')
n3 = pd.read_csv(NA / 'N3_what_they_are.csv').set_index(['process', 'kind'])
shows('prep-census-what', f"<td>{100 * n3.loc[('data', 'charged-like'), 'frac_conversion_daughter']:.0f} %</td><td>{100 * n3.loc[('Z_tautau', 'charged-like'), 'frac_conversion_daughter']:.0f} %</td>")
shows('prep-census-what', f"<td>{n3.loc[('data', 'charged-like'), 'd0bs_q50']:.0f}</td><td>{n3.loc[('Z_tautau', 'charged-like'), 'd0bs_q50']:.0f}</td>")
shows('prep-census-what', f"<td>{n3.loc[('data', 'neutral-like'), 'energy_q50']:.2f}</td><td>{n3.loc[('Z_tautau', 'neutral-like'), 'energy_q50']:.2f}</td>")
shows('prep-census-what', f"<td>{100 * n3.loc[('data', 'neutral-like'), 'frac_within_10deg_of_accepted_track']:.0f} %</td><td>{100 * n3.loc[('Z_tautau', 'neutral-like'), 'frac_within_10deg_of_accepted_track']:.0f} %</td>")
cod = pd.read_csv(NA / 'N3_calorimeter_origin_data.csv').set_index(['kind', 'origin'])
com = pd.read_csv(NA / 'N3_calorimeter_origin_Z_tautau.csv').set_index(['kind', 'origin'])
for o in ['HCAL', 'HPC']:
    shows('prep-census-what', f"<td>{int(cod.loc[('neutral-like', o), 'particles']):,}</td><td>{int(com.loc[('neutral-like', o), 'particles']):,}</td>", o)


# ---------------------------------------------------------------- C20 full run (jobs 61522592, 61523507, 61523238)
R5 = S / 'fullrun/report_c20'
cf = pd.read_csv(R5 / 'cutflow_all.csv').set_index('step')
for st in [8, 9, 10, 11, 12, 15, 16, 17]:
    shows('c20-cutflow', f"<td>{int(cf.loc[st, 'data_N0']):,}</td><td>{cf.loc[st, 'data/mc_N0']:.4f}</td><td>{int(cf.loc[st, 'data_C20']):,}</td><td>{cf.loc[st, 'data/mc_C20']:.4f}</td>", st)
if any(cf.loc[st, 'data_N0'] != cf.loc[st, 'data_C20'] or abs(cf.loc[st, 'mc_N0'] - cf.loc[st, 'mc_C20']) > 1e-6 for st in range(9)):
    fails.append('cutflow not identical through step 8')
shows('c20-cutflow', f"{cf.loc[17, 'Z_tautau_N0']:,.1f} to {cf.loc[17, 'Z_tautau_C20']:,.1f}")
shows('c20-cutflow', f"{cf.loc[17, 'yy_qq_N0']:.1f} to {cf.loc[17, 'yy_qq_C20']:.1f}")
shows('c20-cutflow', f"{cf.loc[17, 'mc_N0']:,.1f} to {cf.loc[17, 'mc_C20']:,.1f}")
mm = pd.read_csv(R5 / 'membership_c20_vs_n0.csv'); mm = mm[mm.year == 'all'].set_index('process')
shows('c20-cutflow', f"<td>{int(mm.loc['data', 'leaving'])}</td><td>{int(mm.loc['data', 'entering'])}</td>")
for proc in ['Z_tautau', 'yy_qq', 'yy_ll']:
    shows('c20-cutflow', f"<td>{mm.loc[proc, 'leaving_sumw']:.1f}</td><td>{mm.loc[proc, 'entering_sumw']:.1f}</td>", proc)
rk = pd.read_csv(R5 / 'ranked_chi2_all_years.csv').set_index('variable')
for v in ['leadtrack_hemi1_p', 'exclusive_pair_code', 'erad_over_ebeam', 'leadtrack_hemi1_p_over_pbeam', 'exclusive_hemi0_hadron_source',
          'exclusive_hemi1_nearby_diphoton_mass', 'exclusive_hemi0_hcal_mean', 'exclusive_hemi0_nearby_diphoton_mass', 'exclusive_hemi0_reason',
          'exclusive_hemi0_hadron_photon_mass', 'exclusive_hemi1_reason', 'visible_tautau_mass', 'prad_over_pbeam']:
    shows('c20-ranked', f"<td>{rk.loc[v, 'chi2_N0']:.1f}</td><td>{rk.loc[v, 'chi2_B20']:.1f}</td><td>{rk.loc[v, 'chi2_C20']:.1f}</td>", v)
if rk['C20_minus_N0'].max() > 5:
    fails.append('a variable is worse than N0 by more than 5 units')
for fig_slide, v in [('c20-fig-mvis', 'visible_tautau_mass'), ('c20-fig-prad', 'prad_over_pbeam'), ('c20-fig-reason', 'exclusive_hemi0_reason'),
                     ('c20-fig-hpm', 'exclusive_hemi0_hadron_photon_mass')]:
    shows(fig_slide, f"{rk.loc[v, 'chi2_N0']:.1f} (N0), {rk.loc[v, 'chi2_B20']:.1f} (B20), {rk.loc[v, 'chi2_C20']:.1f} (C20)", v)
for fs, v in [('c20-fig-other', 'erad_over_ebeam'), ('c20-fig-pair', 'exclusive_pair_code')]:
    shows(fs, f"{rk.loc[v, 'chi2_N0']:.1f} (N0), {rk.loc[v, 'chi2_B20']:.1f} (B20), {rk.loc[v, 'chi2_C20']:.1f} (C20)", v)
af = pd.read_csv(R5 / 'out/A_chi2_fixed_binning.csv'); af = af[af.view == 'all'].set_index(['variable', 'run'])
for v in ['evis', 'pt']:
    shows('c20-ranked', f"<td>{af.loc[(v, 'N0'), 'chi2']:.1f}</td><td>{af.loc[(v, 'B20'), 'chi2']:.1f}</td><td>{af.loc[(v, 'C20'), 'chi2']:.1f}</td>", v)
shows('concl-definition', f"70.7 to {af.loc[('visible_tautau_mass', 'C20'), 'chi2']:.1f} / 23")
shows('concl-definition', f"86.6 to {af.loc[('evis', 'C20'), 'chi2']:.1f} / 21")
shows('concl-definition', f"186.8 to {af.loc[('prad_over_pbeam', 'C20'), 'chi2']:.1f} / 40")
yp = pd.read_csv(R5 / 'chi2_year_point.csv').set_index(['variable', 'view'])
for vw in ['year-1992', 'year-1993', 'year-1994', 'year-1995', 'point-1993_89p4', 'point-1993_93p0']:
    r = yp.loc[('visible_tautau_mass', f'all-years-baseline/{vw}')]
    shows('c20-years', f"<td>{r.chi2_N0:.1f}</td><td>{r.chi2_B20:.1f}</td><td>{r.chi2_C20:.1f}</td>", vw)
fl = pd.read_csv(R5 / 'flagged_worse_than_5.csv').drop_duplicates(subset=['variable', 'chi2_old', 'chi2_new'])
for _, r in fl.iterrows():
    shows('c20-years', f"<td>{r.chi2_old:.1f}</td><td>{r.chi2_new:.1f}</td>", (r.view, r.variable))
B = pd.read_csv(R5 / 'out/B_c20_vs_b20_no_photon.csv')
if int(B.events.iloc[0]) != 1499574 or B.frac_equal_1e6.iloc[:3].min() < 1:
    fails.append('C20 vs B20 identity check')
shows('c20-consistency', '1,499,574'); shows('c20-consistency', f"{int(B.events.iloc[5]):,} events")
Cc = pd.read_csv(R5 / 'out/C_codes_565758_events.csv'); cd_ = Cc[Cc.process == 'data']
shows('c20-consistency', f"{len(cd_)} ({int((cd_.n_pass > 0).sum())} with a passing record)")
if pd.read_csv(R5 / 'out/D_dropped_counters_invalid.csv').frac_invalid.max() != 0:
    fails.append('dropped counters invalid')
RP = S / 'rho_pass/compare'
r4 = pd.read_csv(RP / 'R4_datamc_chi2.csv'); r4a = r4[r4.category == 'all'].set_index(['passname', 'variable'])
for v in ['m_pipi0', 'cos_star', 'x_rho', 'e_pi0']:
    shows('c20-rhopass', f"<td>{r4a.loc[('old', v), 'chi2_shape']:.1f}</td><td>{r4a.loc[('new', v), 'chi2_shape']:.1f}</td>", v)
shows('c20-rhopass', '<td>520.6</td><td>151.4</td>')
for pn, val in [('old', '520.6'), ('obj_n0', '219.4'), ('obj_c20', '149.3'), ('new', '151.4')]:
    if f"{r4a.loc[(pn, 'hemi_vis_mass'), 'chi2_shape']:.1f}" != val:
        fails.append(f'rho pass hemi mass {pn}')
r0 = pd.read_csv(RP / 'R0_yields_categories.csv').set_index(['passname', 'composition'])
for pn in ['old', 'new']:
    q = r0.loc[(pn, 'mc_truth_rho')]
    shows('c20-rhopass', f"{q.frac_pair:.4f} / {q.frac_merged:.4f}", pn); shows('c20-rhopass', f"{q.frac_single:.4f} / {q.frac_fallback:.4f}", pn)
r1 = pd.read_csv(RP / 'R1_category_migration.csv')
r1c = r1[r1.from_cat.isin(['pair', 'merged', 'single', 'fallback'])]
if (r1c[(r1c.from_cat != r1c.to_cat)].fraction > 0).any():
    fails.append('rho pass: off-diagonal migration')
if int(r1[r1.from_cat == 'found in ref only'].fraction.iloc[0]) != 5966:
    fails.append('rho pass: legs only in old')
r3 = pd.read_csv(RP / 'R3_truth_response.csv').set_index(['passname', 'category'])
for pn in ['old', 'new']:
    shows('c20-rhopass', f"{r3.loc[(pn, 'all'), 'dm_pipi0_median']:.4f}", pn)
    shows('c20-rhopass', f"<td>{r3.loc[(pn, 'all'), 'dm_pipi0_halfwidth']:.4f}</td>", pn)
    shows('c20-rhopass', f"<td>{r3.loc[(pn, 'all'), 'r_e_pi0_median']:.4f}</td>", pn)
r4m = r4.set_index(['passname', 'variable', 'category'])
for cat in ['all', 'merged']:
    o, n_ = r4m.loc[('old', 'm_pipi0', cat)], r4m.loc[('new', 'm_pipi0', cat)]
    shows('c20-rhopass-rate', f"<td>{int(o.data):,}</td><td>{o.mc:,.1f}</td><td>{int(n_.data):,}</td><td>{n_.mc:,.1f}</td><td>{o.chi2_rate:.1f} / {n_.chi2_rate:.1f} ({int(o.ndf_rate)})</td>", cat)


# ---------------------------------------------------------------- ML inputs on v2 files (2026-11-18)
import json
EV = Path('/Users/avencastmini/ZtautauLEP/tmp/ml_v2_inputs_20261118/evidence')
ml = {k: json.load(open(EV / f'stages-{k}.json')) for k in ['ztautau', 'data']}
for key, fmt_ in [('written', '{:.2f}'), ('converter_emnc_rule', '{:.3f}'), ('tokens', '{:.2f}')]:
    vals = [fmt_.format(ml[s_][v]['per_event_mean'][key]) for s_ in ['ztautau', 'data'] for v in ['v1', 'v2']]
    shows('c20-mlinputs', '</td>'.join(f'<td>{x}' for x in vals) + '</td>', key)
cap = [ml[s_][v]['per_event_mean']['converter_capacity_dropped'] for s_ in ['ztautau', 'data'] for v in ['v1', 'v2']]
shows('c20-mlinputs', f'<td>{cap[0]:.3f}</td><td>0</td><td>{cap[2]:.3f}</td><td>{cap[3]:.4f}</td>')
if cap[1] != 0:
    fails.append('capacity drops on Z_tautau v2 not zero')
fate = {s_: ml[s_]['matched']['removed_by_tau_analysis_per_event_by_v1_converter_fate'] for s_ in ['ztautau', 'data']}
shows('c20-mlinputs', f"charged or other {fate['ztautau']['charged_or_other/token']:.2f} | {fate['data']['charged_or_other/token']:.2f}")
shows('c20-mlinputs', f"neutral {fate['ztautau']['neutral/token']:.2f} | {fate['data']['neutral/token']:.2f}")


# ---------------------------------------------------------------- ML on the new inputs (2026-11-18)
MLD = Path('/Users/avencastmini/ZtautauLEP/tmp/ml_v2_inputs_20261118')
import re as _re
def _summ(model):
    t = open(MLD / model / 'all/summary.md').read()
    rows = {}
    for l in t.splitlines():
        c = [x.strip() for x in l.split('|')[1:-1]]
        if len(c) == 12: rows[c[0]] = c
        if len(c) == 4 and c[0] in ('Classic', 'ML'): rows[c[0]] = c
    return rows
SM = {m: _summ(m) for m in ['eval_V0', 'eval_c20', 'eval_c20sum']}
for m, col in [('eval_V0', 0), ('eval_c20', 1), ('eval_c20sum', 2)]:
    acc = SM[m]['ML'][1]; chi = SM[m]['ML'][3].split('/')[0]
    for sl in (['ml-first'] if col < 2 else []) + ['ml-result']:
        if not (sl == 'ml-first' and col == 2):
            shows(sl, acc, (m, 'acc')); shows(sl, chi, (m, 'chi2'))
    for ch in ['rhorho', 'pirho']:
        shows('ml-result', SM[m][ch][4].split('±')[0], (m, ch, 'purity'))
    shows('ml-result', f"{SM[m]['pipi'][2].split('±')[0]} / {SM[m]['pipi'][4].split('±')[0]}", (m, 'pipi'))
    for ch in ['rhorho', 'pipi']:
        r = SM[m][ch][11].replace('±', '\\pm'); shows('ml-result', r, (m, ch, 'data/mc'))
for m in ['eval_V0', 'eval_c20']:
    shows('ml-first', f"{SM[m]['rhorho'][4].split('±')[0]} / ", (m, 'rr'))
    shows('ml-first', f"{SM[m]['erho'][4].split('±')[0]} / {SM[m]['murho'][4].split('±')[0]}", m)
cmp_ = open(MLD / 'eval_c20sum/compare.md').read()
allrow = [l for l in cmp_.splitlines() if l.startswith('| all | data |')][0].split('|')
nullrow = [l for l in cmp_.splitlines() if l.startswith('| all | null |')][0].split('|')
for k, v in enumerate(allrow[3:6]):
    shows('ml-result', f'<td>{float(v):.4f}</td>', ('auc', k))
for k, v in enumerate(allrow[6:9]):
    shows('ml-result', f'<td>{float(v):.2f}</td>', ('readout', k))
for k, v in enumerate(nullrow[3:6]):
    shows('ml-result', f'<td>{float(v):.4f}</td>', ('null', k))
per95 = [l for l in cmp_.splitlines() if l.startswith('| 1995 | data |')][0].split('|')
shows('ml-limits', f'{float(per95[5]):.3f} against {float(per95[4]):.3f}')
for cls, lab in [('Ztautau_rhorho', 'rhorho'), ('Ztautau_pirho', 'pirho'), ('Ztautau_others', 'others')]:
    r = [l for l in cmp_.splitlines() if l.startswith(f'| {cls} |')][0].split('|')
    shows('ml-result', '</td>'.join(f'<td>{x.strip()}' for x in r[2:5]) + '</td>', cls)
rp = pd.read_csv(MLD / 'eval_c20sum/rho-parts/rho_parts.csv').set_index(['part', 'model'])
for part in ['0', '1', '2', '3+', 'all']:
    shows('ml-rhoparts', f"<td>{rp.loc[(part, 'C20'), 'wrong_rho_legs_minus_ref']:.0f}</td><td>{rp.loc[(part, 'new'), 'wrong_rho_legs_minus_ref']:.0f}</td>", part)
shows('ml-rhoparts', f"{rp.loc[('1', 'new'), 'rho_pur_at_ref_eff']:.3f} against V0's {rp.loc[('1', 'V0'), 'rho_pur_at_ref_eff']:.3f}")
NT = MLD / 'rho_study/neutral_types/out/tables'
rpn = pd.read_csv(NT / 'rho_parts.csv').set_index('part')
for part in ['0', '1', '2', '3+']:
    q = rpn.loc[part]
    shows('ml-parts', f"<td>{q.rho_pur_V0:.3f}</td><td>{q.rho_pur_new:.3f}</td><td>{q.rho_pur_new_at_V0_eff:.3f}</td><td>{100 * q.share_of_total_extra_wrong:.1f} %</td>", part)
sj = json.load(open(NT / 'summary.json'))
for part, v in sj['photon_part_shares_true_rho'].items():
    shows('ml-parts', f'<td>{100 * v:.1f} %</td>', part)
rt = pd.read_csv(NT / 'rates_data_mc.csv'); rt = rt[(rt.scope == 'removed') & (rt.year == 'all')].set_index('type')
for ty in ['rejected_HCAL_only', 'C20_dropped_HCAL_only', 'C20_dropped_HPC', 'rejected_HPC_code69', 'rejected_HPC_code59', 'charged_conv_tagged']:
    shows('ml-types', f"<td>{rt.loc[ty, 'rate_mc']:.3f}</td><td>{rt.loc[ty, 'rate_data']:.3f}</td><td>{rt.loc[ty, 'data_over_mc']:.2f}</td>", ty)
nt = pd.read_csv(NT / 'neutral_types.csv').set_index(['type', 'sample'])
if nt.loc[('rejected_HCAL_only', 'mc'), 'frac_V0_token'] != 0 or nt.loc[('rejected_HCAL_only', 'data'), 'frac_V0_token'] != 0:
    fails.append('rejected HCAL-only were V0 tokens')
la = pd.read_csv(NT / 'loss_attribution.csv').set_index('group')
shows('ml-types', f"{la.loc['only:rejected_HPC_code69', 'acc_V0']:.3f} to {la.loc['only:rejected_HPC_code69', 'acc_new']:.3f}")
cd = pd.read_csv(NT / 'candidates.csv').set_index('candidate')
for cand in ['energy|removed_neutral_any|cone10|emin0.0', 'count|removed_neutral_any|cone10|emin0.0', 'energy|removed_neutral_any|cone20|emin0.3',
             'energy|removed_neutral_any|coneall|emin0.0', 'count|conv_tagged_removed_tracks|all|0', 'count|selected_conversion_photons|all|0']:
    q = cd.loc[cand]
    g = lambda x: '0.000' if abs(x) < 0.0005 else f'+{x:.3f}'
    shows('ml-candidates', f"<td>{100 * q.nonzero_mc:.1f} | {100 * q.nonzero_data:.1f} %</td><td>{q.mean_ratio_all:.3f}</td><td>{q.auc_data_vs_mc:.3f}</td><td>{g(q.gain_part0)}</td><td>{g(q.gain_part1)}</td><td>{g(q.gain_part2)}</td>", cand)
rs = json.load(open(MLD / 'rho_study/out/rho_study.json'))
if rs['matching']['matched'] != 2645406:
    fails.append('rho study matched events')
gi = rs['groups']['a_identical']
shows('ml-where', f"{gi['acc_V0']:.3f} to {gi['acc_new']:.3f}")
v0 = _val_losses_check = None
import re as _r2
for log, ep, val in [('v0.log', 12, '0.4462')]:
    t = open(MLD / 'loss_diagnosis' / log, 'rb').read().decode('utf-8', 'replace')
    if f'epoch={ep}_train=' not in t or f'_val={val}.ckpt' not in t:
        fails.append(f'loss log {log}')
# ---------------------------------------------------------------- neutrino model on the c20sum inputs (2026-11-19)
NUC = open(MLD / 'eval_c20sum_nu/compare.md').read().splitlines()
nuy = {c[0]: c for c in ([x.strip() for x in l.strip().strip('|').split('|')] for l in NUC if l.startswith('| ')) if len(c) == 13}
nuch = {c[0]: c for c in ([x.strip() for x in l.strip().strip('|').split('|')] for l in NUC if l.startswith('| ')) if len(c) == 3}
for yr, lab in [('all', 'All years'), ('1992', '1992'), ('1993', '1993'), ('1994', '1994'), ('1995', '1995')]:
    shows('ml-nu-result', f'<td>{lab}</td><td>{nuy[yr][1]}</td><td>{nuy[yr][2]}</td>', yr)
for k, leg in enumerate(['<LaTeX formula="e" /> leg', '<LaTeX formula="\\mu" /> leg', '<LaTeX formula="\\pi" /> leg',
                         '<LaTeX formula="\\rho" /> leg', 'Other leg']):
    shows('ml-nu-result', f'<td>{leg}</td><td>{nuy["all"][3 + 2 * k]}</td><td>{nuy["all"][4 + 2 * k]}</td>', leg)
NUL = {'pipi': '\\pi\\pi', 'pirho': '\\pi\\rho', 'rhorho': '\\rho\\rho', 'erho': 'e\\rho', 'murho': '\\mu\\rho', 'epi': 'e\\pi',
       'mupi': '\\mu\\pi', 'emu': 'e\\mu', 'ee': 'ee', 'mumu': '\\mu\\mu'}
for ch, lx in NUL.items():
    a, b = nuch[f'channel_{ch}'][1:]
    shows('ml-nu-result', f'<td><LaTeX formula="{lx}" /></td><td>{a}</td><td>{b}</td>', ch)
    if float(b) < float(a) and ch != 'mumu':
        fails.append(f'neutrino target channel {ch} worse')
for ch, lab in [('other_1p1p', 'Other 1p1p'), ('other_tau_tau', 'Other tau tau')]:
    a, b = nuch[f'channel_{ch}'][1:]
    shows('ml-nu-result', f'<td>{lab}</td><td>{a}</td><td>{b}</td>', ch)
if nuch['inclusive'][1:] != nuy['all'][1:3]:
    fails.append('neutrino inclusive row')
shows('summary', f"branch-sign accuracy {nuy['all'][1]} to {nuy['all'][2]}")
# training and job facts exist only in the guide: check each against the 2026-11-19 entries
G = open('/Users/avencastmini/ZtautauLEP/docs/PROJECT_GUIDE.md').read()
_g0 = G.index('### 2026-11-19: neutrino model on the c20sum inputs: preparation')
_g1 = G.index('### 2026-11-19: neutrino model on the c20sum inputs: result')
_g2 = G.find('\n#', _g1 + 5)
GNU = G[_g0:_g2 if _g2 > 0 else None]   # the two 2026-11-19 neutrino entries
for g in ['93 epochs, best val/loss 0.2266 at epoch 92', '94 epochs, 0.2253 at epoch 90', 'job 61039586', 'job 61549776',
          'prediction job 61050578', 'Prediction job 61556327 (45 min; classifier epoch 18, neutrino epoch 92, ema true, label cls, samples 1, steps 10',
          'evaluation job 61077292', 'Evaluation (CPU interactive, 48 min)', '200 epochs, patience 20, top 10 by val/loss',
          '144 per-particle channels, 98 conditions', 'v3 skim, 136/82 channels, old good-run rule', '200 epochs need about 8.5 h',
          '6750f42', 'epochs 0 to 93 of 200', 'please go ahead and prepare it, then run the GPU job']:
    if g not in GNU:
        fails.append(f'guide neutrino: {g}')
for sl, txt in [('ml-nu-setup', '<td>94</td><td>93</td>'), ('ml-nu-setup', '0.2253 at epoch 90</td><td>0.2266 at epoch 92'),
                ('ml-nu-setup', 'job 61039586'), ('ml-nu-setup', 'job 61549776'), ('ml-nu-setup', 'job 61050578'),
                ('ml-nu-setup', 'job 61556327, 45 min; classifier epoch 18, neutrino epoch 92'), ('ml-nu-setup', 'job 61077292'),
                ('ml-nu-setup', 'CPU interactive, 48 min'), ('ml-nu-setup', '200 epochs, patience 20, top 10 by val/loss'),
                ('ml-nu-setup', '144 channels, 98 conditions'), ('ml-nu-setup', '136 per-particle channels, 82 conditions'),
                ('ml-nu-setup', 'About 8.5 h'), ('ml-nu-setup', '6750f42'), ('ml-nu-setup', 'ema true, samples 1, steps 10'),
                ('ml-limits', '93 of 200 epochs'), ('open-items', '93 of 200 epochs'), ('concl-remaining', '93 of 200 epochs'),
                ('provenance', '6750f42'), ('provenance', '61549776, 61556327')]:
    shows(sl, txt)

# muon tag and probe (selection names contain '|', so split the line from the right)
MT = open('/Users/avencastmini/ZtautauLEP/tmp/muon_tnp_20261118/out/tables.md').read().split('\n## ')
nmu = 0
for blk in MT[1:]:
    yr = blk[:4]
    for l in blk.splitlines():
        if not l.startswith('| all |'):
            continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        sel, qty, dat, mcv, rat = '|'.join(c[1:5]), c[5], c[6], c[7], c[8]
        f = lambda x: float(x.split(' ')[0]); e = lambda x: float(x.split(' ')[-1])
        if sel == 'A|p1|c|nominal' and qty == 'linked':
            shows('rel-muon-link', f'<td>{f(dat):.3f}</td><td>{f(mcv):.3f}</td><td><LaTeX formula="{f(rat):.3f}\\pm{e(rat):.3f}" /></td>', yr); nmu += 1
        if sel == 'A|old|u|nominal' and qty == 'linked' and yr == '1992':
            shows('rel-muon-link', f'<td colspan="3">{f(rat):.3f}</td>', yr); nmu += 1
        if sel == 'B|p1|c|nominal' and qty in ('nl1', 'nl2', 'muid'):
            shows('rel-muon-chambers', f'<td>{f(rat):.3f}</td>', (yr, qty)); nmu += 1
if nmu != 17:
    fails.append(f'muon rows matched {nmu}')

# ---------------------------------------------------------------- report numbers
print(f'number checks: {len(fails)} failure(s)')
for f in fails:
    print('  FAIL', f)

# ---------------------------------------------------------------- words, notation
order = [l.split('src:', 1)[1].strip() for l in open(D / 'slides.md') if l.startswith('src:')]
bad = re.compile(r'[τπρμγσθφηχδΔℓ⁺⁻²¹⁴⁵⁶√→←±−×÷≈≤≥°₁₂—]|&lt;|&gt;|Σ|->|\^')


def body(s):
    s = re.sub(r'^---.*?---\n', '', s, count=1, flags=re.S)
    for pat in (r'<!--.*?-->', r'<script.*?</script>', r'<style.*?</style>'):
        s = re.sub(pat, '', s, flags=re.S)
    return s


over = hits_total = 0
for i, f in enumerate(order, 1):
    s = body((D / f).read_text())
    t = re.sub(r'<LaTeX formula="[^"]*"(?: block)? ?/>', '', s)
    t = re.sub(r'<span class="id">.*?</span>', '', t, flags=re.S)
    t = re.sub(r'<ZoomablePlot [^>]*/>', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    hits = [l.strip()[:110] for l in t.splitlines() if bad.search(l)]
    w = re.sub(r'<t[dh][^>]*>.*?</t[dh]>', '', s, flags=re.S)
    w = re.sub(r'<div class="(?:st-cap|st-source|st-sub)"[^>]*>.*?</div>', '', w, flags=re.S)
    w = re.sub(r'<d[td]>.*?</d[td]>', '', w, flags=re.S)
    w = re.sub(r'<span class="(?:tag|badge)[^"]*">.*?</span>', '', w, flags=re.S)
    w = re.sub(r'<[^>]+>', ' ', w)
    w = re.sub(r'^#.*$', '', w, flags=re.M)
    n = len([x for x in re.split(r'\s+', w) if re.search(r'[A-Za-z0-9]', x)])
    exempt = any(k in f for k in ('cover', 'refs-cite'))   # cover and reference list (README)
    flag = '  <-- over' if n > limit and not exempt else ''
    over += bool(flag)
    print(f'{i:3d} {n:4d} {f.rsplit("/", 1)[-1]}{flag}')
    for hh in hits:
        print('      notation?', hh)
    hits_total += len(hits)
print(f'slides {len(order)}, over {limit} words: {over}, notation hits: {hits_total}, number failures: {len(fails)}')
sys.exit(1 if fails else 0)
