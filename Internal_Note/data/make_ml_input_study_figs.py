"""Figures for the ML input study slides (added 2026-11-09): stage B importance and stage C layouts, made from the
study's result tables; three stage-A audit plots copied unchanged. No job is re-run.

1. public/figures/ml-input-study/stage-b-importance.svg
   per input group: all-years classifier accuracy loss when the group is masked (and permuted where run), hold half of
   the stage-B subset, with the stage-A data/MC score (worst-year KS) as the bar colour. From stage-b/importance.csv.
2. public/figures/ml-input-study/stage-c-layouts.svg
   per year and layout: classifier accuracy and pi-pi purity on the full hold half (stage-c/results.csv).
3. public/figures/ml-input-study/stage-a/*.png
   copies of the per-year data/MC audit plots of HAID liquid_expected_photons, RPROCO quality_flag bit 0 and
   BBDXGET response (EveNet-Align workspace/ztautau/input-audit-v3/plots, the local copy of the NERSC
   input-audit-v3-20261108 run).
Writes data/ml-input-study-manifest.tsv (deck path, origin, sha256[:16]) for MANIFEST.md.

Usage (deck root): /Users/avencastmini/miniforge3/bin/python3 data/make_ml_input_study_figs.py
"""
import csv, hashlib, os, shutil
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ART = '/Users/avencastmini/ZtautauLEP/artifacts/ml-input-review-20261108'
AUDIT = '/Users/avencastmini/PycharmProjects/EveNet-Align/workspace/ztautau/input-audit-v3/plots'
OUT = 'public/figures/ml-input-study'
os.makedirs(f'{OUT}/stage-a', exist_ok=True)
BLUE, AMBER, ROSE, INK, MUTED = '#1f6fb2', '#d08a1c', '#b84a62', '#1d2127', '#6b7280'
plt.rcParams.update({'font.family': ['sans-serif'], 'font.sans-serif': ['DejaVu Sans', 'Helvetica', 'Arial'], 'font.size': 11,
                     'axes.edgecolor': MUTED, 'axes.labelcolor': INK, 'xtick.color': MUTED, 'ytick.color': MUTED,
                     'svg.fonttype': 'none', 'axes.spines.top': False, 'axes.spines.right': False})
manifest = []

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]

# ---- 1. stage B importance
rows = list(csv.DictReader(open(f'{ART}/stage-b/importance.csv')))
mask = {r['group']: r for r in rows if r['year'] == 'all' and not r['group'].endswith('_perm')}
perm = {r['group'][:-5]: r for r in rows if r['year'] == 'all' and r['group'].endswith('_perm')}
LABEL = {'track_kin': 'track kinematics (permuted)', 'bbdxget': 'dE/dx BBDXGET', 'elid': 'ELID', 'emnc_energy_sum': 'EMNC energy sum',
         'emnc_core': 'EMNC count / position', 'haid': 'HAID (RICH)', 'event_kin': 'event kinematics (permuted)',
         'track_params': 'track parameters (permuted)', 'hcnc_core': 'HCNC count / energy / position', 'hcnc_layers': 'HCNC layer energies',
         'cone_photons': 'cone-photon globals', 'muid_rawword': 'MUID tag word', 'rproco': 'RPROCO', 'muid_chi2_hitpattern': 'MUID chi2 / hit pattern',
         'sstc': 'SSTC', 'vd_id_bits': 'VD / ID bits', 'xsdst_hcal': 'xsDST HCAL', 'lifetime': 'lifetime globals (permuted)', 'aabtag': 'AABTAG'}
groups = [g for g in LABEL if g in mask]
groups.sort(key=lambda g: float(mask[g]['acc_loss']))
y = np.arange(len(groups))
fig, ax = plt.subplots(figsize=(7.2, 5.6), dpi=100)
ks = np.array([float(mask[g]['stageA_max_ks']) if mask[g]['stageA_max_ks'] not in ('', 'nan') else np.nan for g in groups])
# worst-year KS: take the maximum over the per-year rows
for i, g in enumerate(groups):
    per = [float(r['stageA_max_ks']) for r in rows if r['group'] == g and r['year'] != 'all' and r['stageA_max_ks'] not in ('', 'nan')]
    ks[i] = max(per) if per else np.nan
cmap = matplotlib.colormaps['YlOrRd']
cols = [cmap(0.15 + 0.85 * min(k / 0.85, 1.0)) if not np.isnan(k) else '#c9ced6' for k in ks]
loss = [100 * float(mask[g]['acc_loss']) for g in groups]
ax.barh(y, loss, color=cols, edgecolor=INK, linewidth=0.4, height=0.62, label='masked (value 0, unavailable)')
for i, g in enumerate(groups):
    if g in perm and mask[g]['mode'] != 'permute':
        ax.plot(100 * float(perm[g]['acc_loss']), i, marker='D', color=INK, ms=5, ls='none', label='permuted across events' if i == 0 or 'permuted across events' not in [l.get_label() for l in ax.lines] else None)
ax.set_yticks(y); ax.set_yticklabels([LABEL[g] for g in groups])
ax.set_xlabel('classifier accuracy loss when the group is removed at inference [%]  (all years, hold half)')
ax.set_xscale('symlog', linthresh=1.0); ax.set_xlim(0, 60)
ax.set_xticks([0, 0.5, 1, 2, 5, 10, 20, 40]); ax.set_xticklabels(['0', '0.5', '1', '2', '5', '10', '20', '40'])
ax.axvline(0.5, color=MUTED, lw=0.8, ls=(0, (3, 2))); ax.text(0.52, len(groups) - 0.6, 'zero-loss\nthreshold 0.5 %', color=MUTED, fontsize=8.5, va='top')
sm = matplotlib.cm.ScalarMappable(cmap=cmap, norm=matplotlib.colors.Normalize(0, 0.85)); sm.set_array([])
cb = fig.colorbar(sm, ax=ax, pad=0.01, fraction=0.04); cb.set_label('stage-A data/MC mismodelling (worst-year KS)')
ax.legend(loc='lower right', frameon=False, fontsize=9)
fig.tight_layout(); p = f'{OUT}/stage-b-importance.svg'; fig.savefig(p); plt.close(fig)
manifest.append((p, f'{ART}/stage-b/importance.csv (derived by this script)', sha(p)))

# ---- 2. stage C layouts
res = list(csv.DictReader(open(f'{ART}/stage-c/results.csv')))
years = ['1992', '1993', '1994', '1995', 'all']
LAY = [('v2', '255 ch, full (v2 baseline)', MUTED), ('trim', '208 ch, trim', BLUE), ('leanhaid', '188 ch, lean + HAID', AMBER), ('lean', '136 ch, lean (chosen)', ROSE)]
fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.4), dpi=100)
x = np.arange(len(years)); w = 0.19
for k, (lay, lab, col) in enumerate(LAY):
    acc = [100 * float(next(r for r in res if r['layout'] == lay and r['year'] == yv)['accuracy']) for yv in years]
    pur = [100 * float(next(r for r in res if r['layout'] == lay and r['year'] == yv)['pur_pipi']) for yv in years]
    axes[0].bar(x + (k - 1.5) * w, acc, w, color=col, label=lab)
    axes[1].bar(x + (k - 1.5) * w, pur, w, color=col)
for ax, lab, lo, hi in ((axes[0], 'classifier accuracy [%]', 85, 90), (axes[1], r'$\pi\pi$ purity [%]', 55, 70)):
    ax.set_xticks(x); ax.set_xticklabels(years); ax.set_ylim(lo, hi); ax.set_ylabel(lab); ax.grid(axis='y', color='#e3e6ea', lw=0.6)
    ax.set_axisbelow(True)
axes[0].legend(frameon=False, fontsize=8.5, loc='upper left', ncol=1)
fig.suptitle('Retrained classifiers per layout, full hold half (one training seed each)', fontsize=11, color=INK)
fig.tight_layout(); p = f'{OUT}/stage-c-layouts.svg'; fig.savefig(p); plt.close(fig)
manifest.append((p, f'{ART}/stage-c/results.csv (derived by this script)', sha(p)))

# ---- 3. stage A audit plots, copied
for name in ['x.sDST_HAID_HadronID.liquid_expected_photons.charged.png', 'x.sDST_RPROCO_CombinedTags.quality_flag__bit00.charged.png',
             'x.sDST_BBDXGET_dEdx.response.charged.png']:
    src = f'{AUDIT}/{name}'
    if not os.path.exists(src):
        cands = [f for f in os.listdir(AUDIT) if name.split('.')[2] in f and f.endswith('.charged.png')]
        raise SystemExit(f'missing {src}; candidates {cands[:5]}')
    dst = f'{OUT}/stage-a/{name[2:]}'
    shutil.copyfile(src, dst); manifest.append((dst, src, sha(dst)))

with open('data/ml-input-study-manifest.tsv', 'w') as f:
    for p, o, s in manifest:
        f.write(f'{p}\t{o}\t{s}\n')
print('\n'.join(f'{p}  {s}' for p, _, s in manifest))
