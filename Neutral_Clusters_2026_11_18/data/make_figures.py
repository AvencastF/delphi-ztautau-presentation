"""Figures for Neutral_Clusters_2026_11_18 (internal note, 2026-11-18).

Run from the deck root with a Python that has matplotlib, pandas and Pillow:
    /Users/avencastmini/miniforge3/bin/python data/make_figures.py

1. Redraws: large single-panel figures drawn only from the recorded CSV tables of the visible-mass study
   (tmp/visible_mass_20261117). Every plotted point is a CSV value; nothing is fitted or interpolated.
   Values marked "derived" in SOURCES.md (data minus MC differences, sums) are simple arithmetic on CSV columns.
   The only external numbers are the DELPHI 99-157 noise probabilities, copied from the reference survey
   (tmp/neutral_cluster_refs_20261117/NEUTRAL_CLUSTER_REFERENCES.md, Section 3).
2. Copies: existing study PNGs that have no per-bin CSV (per-variant histograms) are copied unmodified into
   public/figures/copied/.

Palette: stacks use the study's own process colours (plotting.py of the study), so redrawn and copied stacks match.
Comparison plots use a four-colour set checked with the dataviz validator (all checks pass, light surface):
blue #1f5fa8, red #c0392b, teal #2a9d8f, gold #b8860b; series also differ by marker shape. Data are black points.
"""
import shutil
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np
import pandas as pd

ROOT = Path('/Users/avencastmini/ZtautauLEP')
S = ROOT / 'tmp/visible_mass_20261117'
FIG = Path(__file__).resolve().parent.parent / 'public' / 'figures'
FIG.mkdir(parents=True, exist_ok=True)
(FIG / 'copied').mkdir(exist_ok=True)

PROC = ['Z_tautau', 'Bhabha', 'Z_mumu', 'yy_ll', 'yy_qq', 'Z_qq']
PCOL = {'Z_tautau': '#4C72B0', 'Bhabha': '#DD8452', 'Z_mumu': '#55A868', 'yy_ll': '#C44E52',
        'yy_qq': '#8172B3', 'Z_qq': '#937860'}
PLAB = {'Z_tautau': r'$Z\to\tau\tau$', 'Bhabha': 'Bhabha', 'Z_mumu': r'$Z\to\mu\mu$',
        'yy_ll': r'$\gamma\gamma\to\ell\ell$', 'yy_qq': r'$\gamma\gamma\to q\bar q$', 'Z_qq': r'$Z\to q\bar q$'}
C4 = ['#1f5fa8', '#c0392b', '#2a9d8f', '#b8860b']
MK = ['o', 's', '^', 'D']
MC_BLUE = C4[0]

plt.rcParams.update({'font.size': 17, 'axes.titlesize': 17, 'axes.labelsize': 18, 'legend.fontsize': 15,
                     'xtick.labelsize': 15, 'ytick.labelsize': 15, 'axes.spines.top': False,
                     'axes.spines.right': False, 'savefig.dpi': 130})


def save(fig, name):
    fig.savefig(FIG / name, bbox_inches='tight', facecolor='white')
    plt.close(fig)


def label_note(ax, text):
    ax.text(0.02, 0.97, text, transform=ax.transAxes, va='top', fontsize=14)


# ------------------------------------------------------------------ 1. visible mass, nominal
def mvis_stack():
    b = pd.read_csv(S / 'out/A_bins_calib.csv')
    edges = np.r_[b.lo.to_numpy(), b.hi.to_numpy()[-1]]
    c = 0.5 * (b.lo + b.hi)
    fig, (a, r) = plt.subplots(2, 1, figsize=(11, 7.6), sharex=True,
                               gridspec_kw=dict(height_ratios=[2.6, 1], hspace=0.06))
    bottom = np.zeros(len(b))
    for p in reversed(PROC):
        a.bar(b.lo, b[p], width=b.hi - b.lo, bottom=bottom, align='edge', color=PCOL[p], label=PLAB[p],
              edgecolor='white', linewidth=0.6)
        bottom += b[p].to_numpy()
    a.errorbar(c, b.data, yerr=np.sqrt(b.data), fmt='ko', ms=6, label='Data', zorder=5)
    a.set_ylabel('Events / 4 GeV')
    h, l = a.get_legend_handles_labels()
    a.legend(h[::-1], l[::-1], ncol=2, frameon=False, loc='upper right')
    label_note(a, 'calibrated, 1992–1995\n1-prong/1-prong\n'
                  r'rate $\chi^2$ 70.7 / 23' '\n' r'shape $\chi^2$ 68.0 / 22')
    a.set_ylim(0, b.data.max() * 1.35)
    ratio, err, mce = b.ratio, np.sqrt(b.data) / b.mc, b.mc_err / b.mc
    r.fill_between(edges, np.r_[1 - mce, 1 - mce.iloc[-1]], np.r_[1 + mce, 1 + mce.iloc[-1]], step='post',
                   color='0.8', label='MC stat.')
    r.errorbar(c, ratio, yerr=err, fmt='ko', ms=6)
    r.axhline(1, color='k', lw=1)
    r.axvspan(60, 96, color='#b8860b', alpha=0.08)
    r.set_ylim(0.75, 1.35)
    r.set_ylabel('Data / MC')
    r.set_xlabel(r'visible $\tau\tau$ mass [GeV]')
    r.set_xlim(4, 96)
    save(fig, 'mvis_nominal.png')


# ------------------------------------------------------------------ 2. neutral status rates
STATUS = [('sel', 'selected photons'), ('fail', 'failed HPC candidates'), ('norec', 'no-record neutrals'),
          ('unknown', 'photon status unknown')]


def status_vs_angle():
    t = pd.read_csv(S / 'out/G_neutrals_status_abin.csv')
    bins = list(dict.fromkeys(t.abin))
    xl = ['0–2', '2–5', '5–10', '10–20', '20–45', '45–180']
    fig, ax = plt.subplots(figsize=(11, 6.2))
    x = np.arange(len(bins))
    for k, (s, lab) in enumerate(STATUS[:3]):
        q = t[t.status == s].set_index('abin').loc[bins]
        ax.errorbar(x + (k - 1) * 0.12, q.ratio, yerr=q.ratio_err, fmt=MK[k], color=C4[k], ms=9, lw=2,
                    label=lab, capsize=3)
    ax.axhline(1, color='k', lw=1)
    ax.set_xticks(x, xl)
    ax.set_xlabel('angle to the nearest lead track [deg]')
    ax.set_ylabel('data / MC, neutrals per event')
    ax.set_ylim(0.8, 2.15)
    ax.legend(frameon=False, loc='upper left')
    ax.grid(axis='y', alpha=.3)
    save(fig, 'status_vs_angle.png')


def nongam_by_class():
    t = pd.read_csv(S / 'out/G_nongam_rate.csv')
    t = t[t.split.str.startswith('V0 ')].copy()
    names = {'ee': r'$ee$', 'emu': r'$e\mu$', 'epi': r'$e\pi$', 'erho': r'$e\rho$', 'mumu': r'$\mu\mu$',
             'mupi': r'$\mu\pi$', 'murho': r'$\mu\rho$', 'pipi': r'$\pi\pi$', 'pirho': r'$\pi\rho$',
             'rhorho': r'$\rho\rho$', 'others': 'others', 'Zll': 'lepton pair'}
    t['lab'] = [names[s.split()[1]] for s in t.split]
    fig, ax = plt.subplots(figsize=(11, 6.4))
    y = np.arange(len(t))
    ax.errorbar(t.ratio, y, xerr=t.ratio_err, fmt='o', color='k', ms=9, lw=2, capsize=3)
    ax.axvline(1, color='k', lw=1)
    ax.axvline(1.189, color=C4[1], lw=1.5, ls='--', label='all events, 1.189')
    ax.set_yticks(y, t.lab)
    ax.invert_yaxis()
    ax.set_xlabel('data / MC, fraction of events with a non-photon neutral')
    ax.legend(frameon=False, loc='lower right')
    ax.grid(axis='x', alpha=.3)
    save(fig, 'nongam_by_class.png')


# ------------------------------------------------------------------ 3. detector origin
ORIG = ['HCAL', 'HPC', 'FEMC', 'none', 'STIC']
OLAB = {'HCAL': 'HCAL', 'HPC': 'HPC (failed cand.)', 'FEMC': 'FEMC', 'none': 'no shower', 'STIC': 'STIC'}


def origin_rates():
    t = pd.read_csv(S / 'origin/out/T1_rate_nongam_origin.csv').set_index('origin').loc[ORIG]
    fig, (a, r) = plt.subplots(2, 1, figsize=(11, 7.4), sharex=True,
                               gridspec_kw=dict(height_ratios=[2.2, 1], hspace=0.08))
    x = np.arange(len(t))
    a.bar(x, t.mc_per_evt, width=0.6, color=MC_BLUE, alpha=0.85, label='MC')
    a.errorbar(x, t.data_per_evt, yerr=np.sqrt(t.n_data) / (t.n_data / t.data_per_evt), fmt='ko', ms=9,
               label='Data', zorder=5)
    a.set_ylabel('non-photon neutrals / event')
    a.legend(frameon=False)
    r.errorbar(x, t.ratio, yerr=t.ratio_err, fmt='ko', ms=9, capsize=3)
    r.axhline(1, color='k', lw=1)
    r.set_ylim(0.95, 1.5)
    r.set_ylabel('Data / MC')
    r.set_xticks(x, [OLAB[o] for o in t.index])
    save(fig, 'origin_rates.png')


def origin_angle():
    t = pd.read_csv(S / 'origin/out/T2_rate_nongam_origin_nearest_any_track.csv')
    bins = ['[0, 2)', '[2, 5)', '[5, 10)', '[10, 20)', '[20, 45)', '[45, 180)']
    xl = ['0–2', '2–5', '5–10', '10–20', '20–45', '45–180']
    fig, ax = plt.subplots(figsize=(11, 6.4))
    x = np.arange(len(bins))
    for k, o in enumerate(['HCAL', 'HPC', 'FEMC', 'none']):
        q = t[t.origin == o].set_index('nearbin').loc[bins]
        ax.errorbar(x + (k - 1.5) * 0.09, q.ratio, yerr=q.ratio_err, fmt=MK[k], color=C4[k], ms=9, lw=2,
                    capsize=3, label=OLAB[o])
    ax.axhline(1, color='k', lw=1)
    ax.set_yscale('log')
    ax.set_yticks([0.8, 1, 1.5, 2, 3, 5, 7], ['0.8', '1', '1.5', '2', '3', '5', '7'])
    ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_ylim(0.75, 8)
    ax.set_xticks(x, xl)
    ax.set_xlabel('angle to the nearest charged track [deg]')
    ax.set_ylabel('data / MC, neutrals per event')
    ax.legend(frameon=False, loc='upper left')
    ax.grid(axis='y', alpha=.3, which='both')
    save(fig, 'origin_angle.png')


def runblocks():
    t = pd.read_csv(S / 'origin/out/T4_data_runblocks.csv')
    y = pd.read_csv(S / 'origin/out/T1_rate_nongam_origin_year.csv')
    y = y[y.origin == 'HCAL'].set_index('year')
    fig, ax = plt.subplots(figsize=(11, 6))
    x = np.arange(len(t))
    ax.errorbar(x, t.HCAL_per_evt, yerr=t.HCAL_err, fmt='ko', ms=8, capsize=3, label='data, run block')
    for yr in (1992, 1993, 1994, 1995):
        idx = np.flatnonzero(t.year == yr)
        ax.hlines(y.loc[yr, 'mc_per_evt'], idx[0] - 0.4, idx[-1] + 0.4, color=MC_BLUE, lw=3,
                  label='MC, year average' if yr == 1992 else None)
        ax.text(idx.mean(), 0.605, str(yr), ha='center', fontsize=16)
        if yr != 1995:
            ax.axvline(idx[-1] + 0.5, color='0.6', lw=1, ls=':')
    ax.set_xticks(x, [str(i % 6 + 1) for i in range(len(t))])
    ax.set_xlabel('run block within the year (equal data statistics)')
    ax.set_ylabel('non-photon HCAL neutrals / event')
    ax.set_ylim(0.3, 0.63)
    ax.legend(frameon=False, loc='lower left')
    save(fig, 'origin_runblocks.png')


def mass_without_origin():
    t = pd.read_csv(S / 'origin/out/T5_mass_variants.csv').set_index('variant')
    rows = [('m_all', 'nominal'), ('m_no_nongam_STIC', 'no non-photon STIC'),
            ('m_no_nongam_none', 'no non-photon, no shower'), ('m_no_nongam_FEMC', 'no non-photon FEMC'),
            ('m_no_nongam_HPC', 'no failed HPC cand.'), ('m_no_nongam_HCAL', 'no non-photon HCAL'),
            ('m_no_nongam', 'no non-photon at all')]
    fig, ax = plt.subplots(figsize=(9, 6.2))
    y = np.arange(len(rows))
    v = [t.loc[k, 'chi2'] for k, _ in rows]
    ax.barh(y, v, color=[C4[1]] + [C4[0]] * 5 + [C4[2]], height=0.6)
    for i, val in enumerate(v):
        ax.text(val + 0.8, i, f'{val:.1f}', va='center', fontsize=15)
    ax.axvline(23, color='k', lw=1, ls='--')
    ax.text(23.5, len(rows) - 0.5, 'ndf = 23', fontsize=14)
    ax.set_yticks(y, [l for _, l in rows])
    ax.invert_yaxis()
    ax.set_xlabel(r'visible-mass rate $\chi^2$ (23 bins, 4–96 GeV)')
    ax.set_xlim(0, 82)
    save(fig, 'mass_without_origin.png')


# ------------------------------------------------------------------ 4. muon pairs
DELPHI_99_157 = ([0.1, 0.5, 2.5, 5.0], [5.15, 2.21, 0.25, 0.10], [0.18, 0.12, 0.04, 0.03])


def mumu_prob():
    t = pd.read_csv(S / 'noise/out/M4_prob_far_cluster.csv')
    q = t[(t.far_deg == 20) & (t.kind == 'HCAL') & (t.year == 'all')].drop_duplicates()
    fig, ax = plt.subplots(figsize=(11, 6.4))
    ax.errorbar(q.threshold_gev, 100 * q.p_data, yerr=100 * q.p_data_err, fmt='ko', ms=9, lw=2, capsize=3,
                label=r'data, $Z\to\mu\mu$ 1992–95')
    ax.plot(q.threshold_gev, 100 * q.p_mc, 's-', color=MC_BLUE, ms=9, lw=2, label='MC, same selection')
    ax.errorbar(*DELPHI_99_157[:2], yerr=DELPHI_99_157[2], fmt='D--', color=C4[1], ms=9, lw=1.5, capsize=3,
                label='DELPHI 99-157, LEP2 random triggers')
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_xticks([0.1, 0.5, 1, 2.5, 5], ['0.1', '0.5', '1', '2.5', '5'])
    ax.set_xlabel('HCAL cluster energy threshold [GeV]')
    ax.set_ylabel('events with a cluster [%]')
    ax.legend(frameon=False, loc='lower left')
    ax.grid(alpha=.3, which='both')
    save(fig, 'mumu_prob.png')


def mumu_density():
    t = pd.read_csv(S / 'noise/out/M1_rate_kind_angle.csv')
    q = t[(t.kind == 'HCAL') & np.isfinite(t.data_per_evt_sr) & (t.solid_angle_sr > 0)].copy()
    lo = q.abin.str.extract(r'\[([\d.]+),').astype(float)[0]
    hi = q.abin.str.extract(r', ([\d.]+)\)').astype(float)[0]
    c = 0.5 * (lo + hi)
    derr = q.data_per_evt_sr / np.sqrt(q.n_data.clip(lower=1))
    fig, ax = plt.subplots(figsize=(11, 6.4))
    ax.errorbar(c, q.data_per_evt_sr, xerr=0.5 * (hi - lo), yerr=derr, fmt='ko', ms=8, capsize=2, label='data')
    ax.errorbar(c, q.mc_per_evt_sr, xerr=0.5 * (hi - lo), fmt='s', color=MC_BLUE, ms=8, label='MC')
    ax.set_yscale('log')
    ax.axvline(20, color='0.5', ls=':')
    ax.axvline(45, color='0.5', ls=':')
    ax.set_xlabel('angle of the HCAL neutral to the nearest muon [deg]')
    ax.set_ylabel(r'HCAL neutrals / event / sr')
    ax.legend(frameon=False, loc='upper right')
    ax.grid(alpha=.3, which='both', axis='y')
    save(fig, 'mumu_density.png')


def mumu_runblocks():
    t = pd.read_csv(S / 'noise/out/M7_runblocks.csv')
    mu, ta = t[t['sample'] == 'mumu'].reset_index(drop=True), t[t['sample'] == 'tau'].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(11, 6))
    x = np.arange(len(mu))
    ax.errorbar(x - 0.1, ta.far20_HCAL_per_evt, yerr=ta.err, fmt='s', color=C4[1], ms=8, capsize=3,
                label=r'$\tau\tau$ data')
    ax.errorbar(x + 0.1, mu.far20_HCAL_per_evt, yerr=mu.err, fmt='ko', ms=8, capsize=3, label=r'$\mu\mu$ data')
    for k, yr in enumerate((1992, 1993, 1994, 1995)):
        idx = np.flatnonzero(mu.year == yr)
        ax.text(idx.mean(), 0.215, str(yr), ha='center', fontsize=16)
        if yr != 1995:
            ax.axvline(idx[-1] + 0.5, color='0.6', lw=1, ls=':')
    ax.set_xticks(x, [str(i % 6 + 1) for i in range(len(mu))])
    ax.set_xlabel('run block within the year')
    ax.set_ylabel('far HCAL neutrals / event')
    ax.set_ylim(0, 0.235)
    ax.legend(frameon=False, loc='upper center', bbox_to_anchor=(0.5, 1.13), ncol=2)
    save(fig, 'mumu_runblocks.png')


def transfer():
    t = pd.read_csv(S / 'noise/out/M6_transfer.csv')
    t = t[t.year == 'all']
    cases = [('HCAL', '>=45', r'HCAL, $\geq 45^\circ$'), ('HCAL', '20-45', r'HCAL, 20–45$^\circ$'),
             ('FEMC', '>=45', r'FEMC, $\geq 45^\circ$'), ('none', '>=45', r'no shower, $\geq 45^\circ$')]
    obs, pred = [], []
    for kind, band, _ in cases:
        d = t[(t.kind == kind) & (t.band == band) & (t['sample'] == 'data')].iloc[0]
        m = t[(t.kind == kind) & (t.band == band) & (t['sample'] == 'MC')].iloc[0]
        obs.append(d.observed_tau - m.observed_tau)
        pred.append(d.predicted_from_mumu - m.predicted_from_mumu)
    fig, ax = plt.subplots(figsize=(11, 6))
    x = np.arange(len(cases))
    ax.bar(x - 0.2, obs, 0.38, color='0.25', label=r'observed in $\tau\tau$: data $-$ MC')
    ax.bar(x + 0.2, pred, 0.38, color=C4[3], label=r'predicted from $\mu\mu$: data $-$ MC')
    for i in range(len(cases)):
        ax.text(x[i] - 0.2, obs[i] + 40, f'{obs[i]:.0f}', ha='center', fontsize=15)
        ax.text(x[i] + 0.2, pred[i] + 40, f'{pred[i]:.0f}', ha='center', fontsize=15)
    ax.set_xticks(x, [c[2] for c in cases])
    ax.set_ylabel('neutrals, summed over 1992–95')
    ax.set_ylim(0, 2650)
    ax.legend(frameon=False, loc='upper right')
    save(fig, 'transfer.png')


# ------------------------------------------------------------------ 5. variants
VSEL = [('N0', 'N0 all'), ('N2', 'N2 far HCAL > 20°'), ('N4', 'N4 no-record dropped'), ('N5', 'N5 photons only')]


def mvis_ratio_variants():
    t = pd.read_csv(S / 'variants/out/V2_mvis_ranges.csv')
    order = ['4-20', '20-40', '40-60', '60-75', '75-96']
    fig, ax = plt.subplots(figsize=(11, 6.2))
    x = np.arange(len(order))
    for k, (s, lab) in enumerate(VSEL):
        q = t[t.selection == s].set_index('range').loc[order]
        ax.errorbar(x + (k - 1.5) * 0.1, q.ratio, yerr=q.ratio_err, fmt=MK[k], color=C4[k], ms=9, lw=2,
                    capsize=3, label=lab)
    ax.axhline(1, color='k', lw=1)
    ax.set_xticks(x, [o + ' GeV' for o in order])
    ax.set_xlabel(r'visible $\tau\tau$ mass range')
    ax.set_ylabel('data / MC')
    ax.set_ylim(0.95, 1.2)
    ax.legend(frameon=False, loc='upper left')
    ax.grid(axis='y', alpha=.3)
    save(fig, 'mvis_ratio_variants.png')


# ------------------------------------------------------------------ 6. rho by photon count
PARTS = ['0', '1', '2', '3+']


def rho_hmass_chi2():
    t = pd.read_csv(S / 'variants/out_rho/R3_hemi_mass_datamc.csv')
    sels = [('N0', 'N0 all'), ('N1', 'N1 far HCAL > 10°'), ('N4', 'N4 no-record dropped'), ('N5', 'N5 photons only')]
    fig, ax = plt.subplots(figsize=(8.5, 6.4))
    x = np.arange(len(PARTS))
    for k, (s, lab) in enumerate(sels):
        v = [t[(t.split == f'part {p}') & (t.selection == s)].chi2.iloc[0] for p in PARTS]
        ax.bar(x + (k - 1.5) * 0.2, v, 0.19, color=C4[k], label=lab)
    ax.axhline(26, color='k', ls='--', lw=1)
    ax.text(3.45, 30, 'ndf 26', fontsize=14, ha='right')
    ax.set_xticks(x, [f'part {p}' for p in PARTS])
    ax.set_xlabel('selected photons in the hemisphere')
    ax.set_ylabel(r'hemisphere mass rate $\chi^2$')
    ax.legend(frameon=False, loc='upper right', fontsize=14)
    save(fig, 'rho_hmass_chi2.png')


def rho_matched():
    t = pd.read_csv(S / 'variants/out_rho/R4_dropped_object_truth.csv')
    t = t[(t['mode'] == 'rho') & (t.cone_deg == 3)]
    kinds = [('HCAL-only', 'HCAL-only'), ('other non-photon', 'other no-record'), ('failed HPC', 'failed HPC')]
    fig, ax = plt.subplots(figsize=(11, 6))
    x = np.arange(3)
    for k, (kind, lab) in enumerate(kinds):
        e = [t[(t.part == p) & (t.neutral == kind)].energy_frac_matched.iloc[0] for p in PARTS[:3]]
        n = [t[(t.part == p) & (t.neutral == kind)].frac_matched.iloc[0] for p in PARTS[:3]]
        ax.bar(x + (k - 1) * 0.27, np.array(e) * 100, 0.25, color=C4[k], label=f'{lab}: energy')
        ax.bar(x + (k - 1) * 0.27, np.array(n) * 100, 0.25, fill=False, hatch='//', edgecolor='k', lw=0.8,
               label='by count (hatched)' if k == 0 else None)
    ax.set_xticks(x, ['part 0', 'part 1', 'part 2'])
    ax.set_ylabel(r'matched to a generator $\pi^0$ photon [%]')
    ax.set_ylim(0, 100)
    ax.legend(frameon=False, loc='upper right', fontsize=14)
    save(fig, 'rho_matched.png')


# ------------------------------------------------------------------ copies
COPIES = [
    ('variants/out_rho/PR_hmass_part_1_N0.png', 'copied/PR_hmass_part_1_N0.png'),
    ('variants/out_rho/PR_hmass_part_1_N5.png', 'copied/PR_hmass_part_1_N5.png'),
]


def copies():
    for src, dst in COPIES:
        shutil.copyfile(S / src, FIG / dst)


# ------------------------------------------------------------------ 7. cone scan (job 61500458, 2026-11-18)
CS = S / 'variants/out_cone'
CONES = [5, 10, 15, 20, 30, 45]
XPOS = {'A': 0, **{f'B{c}': c for c in CONES}, 'N0': 60}
RCOL = {'rho part 0': C4[1], 'rho part 1': C4[0], 'rho part 2': C4[2]}
RLAB = {'rho part 0': r'part 0 (no selected photon, 11.6 %)', 'rho part 1': 'part 1 (55.9 %)', 'rho part 2': 'part 2 (26.2 %)'}


def cone_axis(ax):
    ax.set_xticks([0] + CONES + [60], ['A'] + [str(c) for c in CONES] + ['N0'])
    ax.set_xlabel('cone half-angle of B around the lead track [deg]')
    ax.axvline(20, color='0.6', ls=':', lw=1.2)


def cone_rho(col, ylabel, name, ref0=False):
    t = pd.read_csv(CS / 'S1_signal_response.csv')
    fig, ax = plt.subplots(figsize=(11, 6.2))
    for k, (g, lab) in enumerate(RLAB.items()):
        q = t[t.group == g].set_index('selection')
        xs = list(XPOS.values()); ys = [q.loc[s, col] for s in XPOS]
        ax.plot(xs[1:-1], ys[1:-1], marker=MK[k], color=RCOL[g], ms=9, lw=2, label=lab)
        ax.plot([xs[0]], [ys[0]], marker=MK[k], color=RCOL[g], ms=11, mfc='white', mew=2)
        ax.plot([xs[-1]], [ys[-1]], marker=MK[k], color=RCOL[g], ms=11, mfc='white', mew=2)
    ax.plot([], [], 'o', color='0.4', mfc='white', mew=2, ms=10, label='open: A (left), N0 (right)')
    if ref0:
        ax.axhline(0, color='k', lw=1)
    cone_axis(ax)
    ax.set_ylabel(ylabel)
    ax.legend(frameon=False, fontsize=14, loc='best')
    ax.grid(axis='y', alpha=.3)
    save(fig, name)


def cone_k0l():
    t = pd.read_csv(CS / 'S6_summary.csv').set_index('selection')
    fig, ax = plt.subplots(figsize=(11, 6.0))
    for k, (opt, lab) in enumerate([('B', 'B (cone in every hemisphere)'), ('C', 'C (cone only in part 0, A elsewhere)')]):
        ax.plot(CONES, [t.loc[f'{opt}{c}', 'k0l_e_shift'] for c in CONES], marker=MK[k], color=C4[k], ms=9, lw=2, label=lab)
    ax.plot([0], [t.loc['A', 'k0l_e_shift']], 'D', color='0.3', ms=11, label='A (drop all no-record)')
    ax.axhline(0, color='k', lw=1)
    ax.axhline(-1, color='0.5', ls='--', lw=1)
    ax.text(46, -0.85, 'proposed limit (S6, not an owner decision)', fontsize=13, ha='right')
    ax.set_xticks([0] + CONES, ['A'] + [str(c) for c in CONES])
    ax.set_xlabel('cone half-angle around the lead track [deg]')
    ax.set_ylabel(r'$K^0_L$ hemisphere $E$ shift [GeV]')
    ax.legend(frameon=False, loc='lower right')
    ax.axvline(20, color='0.6', ls=':', lw=1.2)
    save(fig, 'cone_k0l.png')


def cone_chi2():
    t = pd.read_csv(CS / 'S4_datamc_chi2.csv')
    t = t[(t.split == 'all') & t.reselected]
    fig, ax = plt.subplots(figsize=(11, 6.2))
    k = 0
    for var, vlab in [('mvis', 'visible mass'), ('evis', r'$E_{\rm vis}$')]:
        q = t[t['var'] == var].set_index('selection')
        for opt, ls in [('B', '-'), ('C', '--')]:
            ax.plot(CONES, [q.loc[f'{opt}{c}', 'chi2'] / q.loc[f'{opt}{c}', 'ndf'] for c in CONES], ls, marker=MK[k],
                    color=C4[k], ms=9, lw=2, label=f'{vlab}, {opt}')
            k += 1
        ax.plot([0], [q.loc['A', 'chi2'] / q.loc['A', 'ndf']], marker=MK[k - 2], color=C4[k - 2], ms=11, mfc='white', mew=2)
        ax.plot([60], [q.loc['N0', 'chi2'] / q.loc['N0', 'ndf']], marker=MK[k - 2], color=C4[k - 2], ms=11, mfc='white', mew=2)
    ax.axhline(1, color='k', lw=1)
    cone_axis(ax)
    ax.set_ylabel(r'data/MC rate $\chi^2$ / ndf')
    ax.set_ylim(0, 4.5)
    ax.plot([], [], 'o', color='0.4', mfc='white', mew=2, ms=10, label='open: A (left), N0 (right)')
    ax.legend(frameon=False, ncol=2, loc='upper left', fontsize=14)
    save(fig, 'cone_chi2.png')


def cone_noise():
    t = pd.read_csv(CS / 'S5_noise_in_cone.csv').groupby('cone_deg')[['expected_data_minus_mc', 'measured_data_minus_mc']].mean()
    fig, ax = plt.subplots(figsize=(11, 6.0))
    ax.plot(t.index, t.measured_data_minus_mc, 'o-', color='k', ms=9, lw=2, label='no-record neutrals inside the cone: data $-$ MC')
    ax.plot(t.index, t.expected_data_minus_mc, 's--', color=C4[3], ms=9, lw=2, label=r'noise expected from $\mu\mu$ density: data $-$ MC')
    ax.axhline(0, color='k', lw=1)
    ax.axvline(20, color='0.6', ls=':', lw=1.2)
    ax.set_xticks(CONES)
    ax.set_xlabel('cone half-angle around the lead track [deg]')
    ax.set_ylabel('neutrals / event (year mean)')
    ax.legend(frameon=False, loc='upper left')
    save(fig, 'cone_noise.png')


CONE_COPIES = [('variants/out_cone/P_evis_N0.png', 'copied/cone_P_evis_N0.png'),
               ('variants/out_cone/P_evis_A.png', 'copied/cone_P_evis_A.png'),
               ('variants/out_cone/P_mvis_B20.png', 'copied/cone_P_mvis_B20.png'),
               ('variants/out_cone/P_mvis_C20.png', 'copied/cone_P_mvis_C20.png')]


def cone_figures():
    cone_rho('dm_median_vs_N0', 'median shift vs N0 [GeV]', 'cone_rho_shift.png', ref0=True)
    cone_rho('dm_halfwidth', 'core half-width [GeV]', 'cone_rho_width.png')
    cone_rho('dm_low_tail', r'fraction with response $< -0.2$ GeV', 'cone_rho_lowtail.png')
    cone_rho('dm_high_tail', r'fraction with response $> +0.2$ GeV', 'cone_rho_hightail.png')
    cone_k0l()
    cone_chi2()
    cone_noise()
    for src, dst in CONE_COPIES:
        shutil.copyfile(S / src, FIG / dst)


# ------------------------------------------------------------------ 8. full run with B20 (job 61502814, 2026-11-18)
FR = S / 'fullrun'
OLDPLOTS = ROOT / 'tmp/rebinning_20261117/replot-calib-chenhua-20261116/plots/all-years-baseline'
NEWPLOTS = FR / 'plots-b20/all-years-baseline'
FULLRUN_COPIES = [
    (OLDPLOTS / 'inclusive_1p1p-selected-visible_tautau_mass-rate_lin.svg', 'copied/fullrun_mvis_old.svg'),
    (NEWPLOTS / 'inclusive_1p1p-selected-visible_tautau_mass-rate_lin.svg', 'copied/fullrun_mvis_b20.svg'),
    (OLDPLOTS / 'inclusive_1p1p-selected-prad_over_pbeam-rate_lin.svg', 'copied/fullrun_prad_old.svg'),
    (NEWPLOTS / 'inclusive_1p1p-selected-prad_over_pbeam-rate_lin.svg', 'copied/fullrun_prad_b20.svg'),
    (OLDPLOTS / 'point-1993_89p4/inclusive_1p1p-selected-visible_tautau_mass-rate_lin.svg', 'copied/fullrun_mvis_1993_89p4_old.svg'),
    (NEWPLOTS / 'point-1993_89p4/inclusive_1p1p-selected-visible_tautau_mass-rate_lin.svg', 'copied/fullrun_mvis_1993_89p4_b20.svg'),
]


def fullrun_mvis_views():
    t = pd.read_csv(FR / 'compare/chi2_by_view_variable.csv')
    t = t[t.variable == 'visible_tautau_mass']
    views = [('all-years-baseline', 'all years'), ('all-years-baseline/year-1992', '1992'),
             ('all-years-baseline/year-1993', '1993'), ('all-years-baseline/year-1994', '1994'),
             ('all-years-baseline/year-1995', '1995')] + [
            (f'all-years-baseline/point-{p}', p.replace('_', ' ').replace('p', '.', 1) if False else p)
            for p in ['1993_89p4', '1993_91p2', '1993_93p0', '1995_89p4', '1995_91p2', '1995_93p0']]
    q = t.set_index('view')
    fig, ax = plt.subplots(figsize=(12, 6.0))
    x = np.arange(len(views))
    old = [q.loc[v, 'chi2_old'] for v, _ in views]; new = [q.loc[v, 'chi2_new'] for v, _ in views]
    ax.bar(x - 0.2, old, 0.38, color='0.55', label='today (all neutrals)')
    ax.bar(x + 0.2, new, 0.38, color=C4[0], label='B20 full run')
    ax.axhline(23, color='k', ls='--', lw=1)
    ax.text(len(views) - 0.6, 75, 'dashed: ndf 23', ha='right', fontsize=13)
    ax.axvline(4.5, color='0.6', ls=':', lw=1.2)
    ax.text(7.5, 68, 'energy points of 1993 and 1995', ha='center', fontsize=13)
    ax.set_xticks(x, [l for _, l in views], rotation=30)
    ax.set_ylabel(r'visible-mass rate $\chi^2$')
    ax.set_ylim(0, 80)
    ax.legend(frameon=False, loc='upper left')
    save(fig, 'fullrun_mvis_views.png')


def fullrun_membership():
    m = pd.read_csv(FR / 'compare/membership.csv').groupby('process')[['leaving_sumw', 'entering_sumw']].sum()
    procs = ['Z_tautau', 'yy_qq', 'yy_ll', 'Z_qq', 'Bhabha', 'Z_mumu']
    fig, ax = plt.subplots(figsize=(11, 5.8))
    x = np.arange(len(procs))
    ax.bar(x - 0.2, [m.loc[p, 'leaving_sumw'] for p in procs], 0.38, color=C4[1], label='leaving (weighted)')
    ax.bar(x + 0.2, [m.loc[p, 'entering_sumw'] for p in procs], 0.38, color=C4[2], label='entering (weighted)')
    for i, p in enumerate(procs):
        ax.text(i - 0.2, m.loc[p, 'leaving_sumw'] + 1.5, f"{m.loc[p, 'leaving_sumw']:.1f}", ha='center', fontsize=13)
        ax.text(i + 0.2, m.loc[p, 'entering_sumw'] + 1.5, f"{m.loc[p, 'entering_sumw']:.1f}", ha='center', fontsize=13)
    ax.set_xticks(x, [PLAB[p] for p in procs])
    ax.set_ylabel('weighted MC events')
    ax.set_ylim(0, 125)
    ax.legend(frameon=False, loc='upper right')
    save(fig, 'fullrun_membership.png')


def fullrun_figures():
    fullrun_mvis_views()
    fullrun_membership()
    for src, dst in FULLRUN_COPIES:
        shutil.copyfile(src, FIG / dst)


# ------------------------------------------------------------------ 9. cost-term pictures (job 61520034, 2026-11-18)
COSTPLOTS = S / 'variants/out_costplots'
COST_COPIES = ['cost_gain_summary_N0_B20_C20.png', 'b_mass_rho_parts.png', 'a_dm_rho_parts_logy.png', 'c_asym_rho_parts.png',
               'd_de_k0l_pi.png', 'e_datamc_hmass_part1_N0.png', 'e_datamc_hmass_part1_B20.png', 'e_datamc_hmass_part1_C20.png']


def cost_copies():
    """Copied unmodified: per-entry histograms are not stored; the plot-vs-table check is check_plot_vs_tables.csv."""
    for f in COST_COPIES:
        shutil.copyfile(COSTPLOTS / f, FIG / 'copied' / f'cost_{f}')


# ------------------------------------------------------------------ 10. preparing C for production (2026-11-18)
SSUMS = S / 'variants/out_showersums'
PCODES = ROOT / 'tmp/neutral_cluster_refs_20261117/photon_codes'


def prep_events_changed():
    t = pd.read_csv(SSUMS / 'H2_change_per_variable.csv')
    vars_ = [('E_rad/E_beam', r'$E_{\rm rad}/E_{\rm beam}$'), ('cone hemi0 / E_beam', 'cone sum\nhemi 0'),
             ('cone hemi1 / E_beam', 'cone sum\nhemi 1'), ('evis_branch [GeV]', 'branching-paper\n$E_{\\rm vis}$')]
    fig, ax = plt.subplots(figsize=(11, 5.6))
    x = np.arange(len(vars_))
    for k, (proc, lab) in enumerate([('data', 'data'), ('Z_tautau', r'$Z\to\tau\tau$ MC')]):
        v = [100 * t[(t.variable == var) & (t.process == proc)].frac_changed.iloc[0] for var, _ in vars_]
        ax.bar(x + (k - 0.5) * 0.38, v, 0.36, color=['0.25', C4[0]][k], label=lab)
        for i, val in enumerate(v):
            ax.text(x[i] + (k - 0.5) * 0.38, val + 0.06, f'{val:.2f}', ha='center', fontsize=14)
    ax.set_xticks(x, [l for _, l in vars_])
    ax.set_ylabel('events changed by S1 [%]')
    ax.set_ylim(0, 4.3)
    ax.legend(frameon=False, loc='upper left')
    save(fig, 'prep_events_changed.png')


def prep_purity():
    t = pd.read_csv(SSUMS / 'H4_classic_purity_migration.csv')
    qs = [('P(classic rho | true rho)', r'$\rho$ efficiency'), ('P(true rho | classic rho)', r'$\rho$ purity'),
          ('P(classic pi | true pi)', r'$\pi$ efficiency'), ('P(true pi | classic pi)', r'$\pi$ purity'),
          ('K0L hemispheres, selected photon no: classic pi', '$K^0_L$ w/o photon:\nclassic $\\pi$')]
    fig, ax = plt.subplots(figsize=(12, 5.8))
    x = np.arange(len(qs))
    for k, sel in enumerate(['N0', 'B20', 'C20']):
        v = [t[(t.selection == sel) & (t.quantity == q)].value.iloc[0] for q, _ in qs]
        ax.bar(x + (k - 1) * 0.27, v, 0.25, color=['0.55', C4[0], C4[2]][k], label=sel if sel != 'N0' else 'N0 (today)')
    for i, (q, _) in enumerate(qs):
        v = t[(t.selection == 'C20') & (t.quantity == q)].value.iloc[0]
        ax.text(x[i], v + 0.03, f'{v:.3f}', ha='center', fontsize=13)
    ax.set_xticks(x, [l for _, l in qs], fontsize=13)
    ax.set_ylabel('fraction (classic ID, MC truth)')
    ax.set_ylim(0, 1)
    ax.legend(frameon=False, ncol=3, loc='upper center')
    save(fig, 'prep_purity.png')


def prep_figures():
    prep_events_changed()
    prep_purity()
    shutil.copyfile(PCODES / 'P2_energy_by_code_data.png', FIG / 'copied' / 'codes_P2_energy_by_code_data.png')
    shutil.copyfile(PCODES / 'P1_code_5658_vs_others.png', FIG / 'copied' / 'codes_P1_code_5658_vs_others.png')


# ------------------------------------------------------------------ 11. census of non-accepted MAIN particles (2026-11-18)
NONACC = S / 'variants/out_nonaccepted'


def census_counts():
    t = pd.read_csv(NONACC / 'N1_per_event_by_year.csv')
    years = [1992, 1993, 1994, 1995]
    fig, ax = plt.subplots(figsize=(11, 5.8))
    x = np.arange(len(years))
    combos = [('data', 'neutral-like', '0.25', 'data, neutral-like'), ('Z_tautau', 'neutral-like', C4[0], r'$Z\to\tau\tau$ MC, neutral-like'),
              ('data', 'charged-like', '0.6', 'data, charged-like'), ('Z_tautau', 'charged-like', C4[2], r'$Z\to\tau\tau$ MC, charged-like')]
    for k, (proc, kind, col, lab) in enumerate(combos):
        v = [t[(t.process == proc) & (t.kind == kind) & (t.year == y)].per_event.iloc[0] for y in years]
        ax.bar(x + (k - 1.5) * 0.2, v, 0.19, color=col, label=lab)
    ax.set_xticks(x, [str(y) for y in years])
    ax.set_ylabel('non-accepted MAIN particles / event')
    ax.set_ylim(0, 1.35)
    ax.legend(frameon=False, ncol=2, loc='upper center', fontsize=14)
    save(fig, 'census_counts.png')


# ------------------------------------------------------------------ 12. C20 full run (jobs 61522592, 61523507, 61523238)
REPC20 = S / 'fullrun/report_c20/figs'
RHOP = S / 'rho_pass/compare'
C20_FIGS = ['visible_tautau_mass', 'prad_over_pbeam', 'erad_over_ebeam', 'exclusive_hemi0_reason', 'exclusive_pair_code',
            'exclusive_hemi0_hadron_photon_mass']


def c20_copies():
    """Composed N0 | B20 | C20 figures and the rho pi0 pass plots, copied unmodified."""
    for v in C20_FIGS:
        shutil.copyfile(REPC20 / f'{v}_N0_B20_C20.png', FIG / 'copied' / f'c20_{v}.png')
    for f in ['P1_m_pipi0_truth_rho_by_category.png', 'P2_m_pipi0_data_mc.png']:
        shutil.copyfile(RHOP / f, FIG / 'copied' / f'rhopass_{f}')


# ------------------------------------------------------------------ 13. ML on the new inputs (2026-11-18)
MLD = ROOT / 'tmp/ml_v2_inputs_20261118'
MUON = ROOT / 'tmp/muon_tnp_20261118/out/plots'


def _val_losses(log):
    import re
    t = re.sub(r'\x1b\[[0-9;]*m', '', open(log, 'rb').read().decode('utf-8', 'replace'))
    d = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'epoch=(\d+)_train=[0-9.]+_val=([0-9.]+)\.ckpt', t)}
    return sorted(d.items())


# c20sum per-epoch validation loss as recorded in the guide entry
# "classifier with summary globals (c20sum) ..." (epochs 4, 10 and 13-21; best 0.4673 at epoch 18)
C20SUM_VAL = {4: 0.491, 10: 0.471, 13: 0.476, 14: 0.471, 15: 0.469, 16: 0.468, 17: 0.469, 18: 0.4673,
              19: 0.4673, 20: 0.468, 21: 0.468}


def ml_loss():
    v0 = _val_losses(MLD / 'loss_diagnosis/v0.log')
    c20 = _val_losses(MLD / 'loss_diagnosis/new.log')
    fig, ax = plt.subplots(figsize=(11, 6.0))
    ax.plot([e for e, _ in v0], [v for _, v in v0], 'o-', color='0.4', ms=6, lw=2, label='V0 (log, 30 epochs)')
    ax.plot([e for e, _ in c20], [v for _, v in c20], 's-', color=C4[1], ms=7, lw=2, label='C20 (log, epochs 0-12 at the time)')
    ax.plot([15], [0.4886], 's', color=C4[1], ms=11, mfc='white', mew=2, label='C20 best, epoch 15 (guide)')
    e = sorted(C20SUM_VAL)
    ax.plot(e, [C20SUM_VAL[k] for k in e], '^', color=C4[2], ms=9, label='C20 + summary globals (guide values)')
    ax.set_xlabel('epoch')
    ax.set_ylabel('validation loss')
    ax.set_ylim(0.43, 0.62)
    ax.legend(frameon=False, loc='upper right', fontsize=14)
    ax.grid(alpha=.3)
    save(fig, 'ml_loss.png')


def ml_types():
    t = pd.read_csv(MLD / 'rho_study/neutral_types/out/tables/rates_data_mc.csv')
    t = t[(t.scope == 'removed') & (t.year == 'all')].set_index('type')
    la = pd.read_csv(MLD / 'rho_study/neutral_types/out/tables/loss_attribution.csv').set_index('group')
    types = [('rejected_HCAL_only', 'rejected HCAL-only'), ('C20_dropped_HCAL_only', 'C20-dropped HCAL-only'),
             ('C20_dropped_HPC', 'C20-dropped HPC'), ('rejected_HPC_code69', 'rejected HPC, code 69'),
             ('rejected_HPC_code59', 'rejected HPC, code 59'), ('rejected_HPC_code39_49', 'rejected HPC, codes 39/49'),
             ('rejected_HPC_code_other', 'rejected HPC, other codes')]
    fig, ax = plt.subplots(figsize=(11, 6.2))
    for k, (ty, lab) in enumerate(types):
        x = t.loc[ty, 'data_over_mc']
        y = 100 * la.loc[f'only:{ty}', 'contribution_to_total_acc_change'] if f'only:{ty}' in la.index else 0.0
        col = C4[1] if ty == 'rejected_HPC_code69' else (C4[3] if ty == 'rejected_HCAL_only' else C4[0])
        ax.scatter([x], [y], s=1400 * t.loc[ty, 'rate_mc'] + 60, color=col, alpha=.85, edgecolor='k')
        ax.annotate(lab, (x, y), textcoords='offset points', xytext=((-150 if ty == 'rejected_HCAL_only' else 10), 8 if k % 2 else -18), fontsize=13)
    ax.axhline(0, color='k', lw=1)
    ax.axvline(1, color='0.6', ls=':')
    ax.set_xscale('log')
    ax.set_xticks([0.7, 1, 1.5, 2, 4, 8], ['0.7', '1', '1.5', '2', '4', '8'])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xlabel('removed particles per event, data / MC')
    ax.set_ylabel('accuracy change [points]')
    ax.set_ylim(-0.55, 0.12)
    ax.text(0.98, 0.04, 'marker area ~ removed per MC event\nrejected HCAL-only: never V0 tokens, plotted at 0',
            transform=ax.transAxes, ha='right', fontsize=12)
    save(fig, 'ml_types.png')


def ml_rho_parts():
    t = pd.read_csv(MLD / 'eval_c20sum/rho-parts/rho_parts.csv')
    parts = ['0', '1', '2', '3+', 'all']
    fig, ax = plt.subplots(figsize=(11, 6.0))
    x = np.arange(len(parts))
    for k, (m, col, lab) in enumerate([('V0', '0.55', 'V0'), ('C20', C4[1], 'C20'), ('new', C4[2], 'C20 + summary globals')]):
        v = [t[(t.part == p) & (t.model == m)].rho_pur_at_ref_eff.iloc[0] for p in parts]
        ax.bar(x + (k - 1) * 0.27, v, 0.25, color=col, label=lab)
        for i, val in enumerate(v):
            ax.text(x[i] + (k - 1) * 0.27, val + 0.01, f'{val:.3f}', ha='center', fontsize=11, rotation=90)
    ax.set_xticks(x, ['part 0', 'part 1', 'part 2', 'part 3+', 'all'])
    ax.set_ylabel("rho-leg purity at V0's efficiency")
    ax.set_ylim(0.4, 0.95)
    ax.legend(frameon=False, ncol=3, loc='upper left')
    save(fig, 'ml_rho_parts.png')


NU_CH = [('pipi', 'pi pi'), ('pirho', 'pi rho'), ('rhorho', 'rho rho'), ('erho', 'e rho'), ('murho', 'mu rho'),
         ('epi', 'e pi'), ('mupi', 'mu pi'), ('emu', 'e mu'), ('ee', 'e e'), ('mumu', 'mu mu'),
         ('other_1p1p', 'other 1p1p'), ('other_tau_tau', 'other tau tau')]


def nu_channel_acc():
    """Branch-sign accuracy per truth channel from eval_c20sum_nu/compare.md: {key: (2026-11-09, new)}."""
    out = {}
    for l in open(MLD / 'eval_c20sum_nu/compare.md').read().splitlines():
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) == 3 and c[0].startswith('channel_'):
            out[c[0][len('channel_'):]] = (float(c[1]), float(c[2]))
    return out


def ml_nu_branch():
    a = nu_channel_acc()
    fig, ax = plt.subplots(figsize=(6.2, 8.6))
    y = np.arange(len(NU_CH))[::-1]
    for k, (col, lab) in enumerate([('0.55', '2026-11-09'), (C4[2], 'new (c20sum)')]):
        ax.barh(y + (0.2 if k == 0 else -0.2), [a[c][k] for c, _ in NU_CH], 0.38, color=col, label=lab)
    ax.set_yticks(y, [lab for _, lab in NU_CH])
    ax.axhline(1.5, color='k', lw=0.8, ls=':')
    ax.set_xlim(0.64, 0.80)
    ax.set_xlabel('branch-sign accuracy')
    ax.legend(frameon=False, loc='lower right', fontsize=13)
    ax.grid(axis='x', alpha=.3)
    save(fig, 'ml_nu_branch.png')


def ml_figures():
    ml_loss()
    ml_types()
    ml_rho_parts()
    ml_nu_branch()
    for f in ['A_linked_1994_runblock.png', 'B_nl2_1995_runblock.png']:
        shutil.copyfile(MUON / f, FIG / 'copied' / f'muon_{f}')


if __name__ == '__main__':
    for f in (mvis_stack, status_vs_angle, nongam_by_class, origin_rates, origin_angle, runblocks,
              mass_without_origin, mumu_prob, mumu_density, mumu_runblocks, transfer, mvis_ratio_variants,
              rho_hmass_chi2, rho_matched, copies, cone_figures, fullrun_figures, cost_copies, prep_figures, census_counts, c20_copies, ml_figures):
        f()
        print('ok', f.__name__)
