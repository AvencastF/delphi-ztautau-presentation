"""Numbers behind the figures drawn in the deck (components NullCurves, ObservablePanels, FitSummary).

Reads the saved plot numbers of the pruned 28-source observed fit and writes small json files next
to this script.  Nothing is refitted.  Run:  python3 data/make_data.py <plots-observed-calibsyst dir>
"""
import json, math, sys
from pathlib import Path
import numpy as np
from statistics import NormalDist

src, out = Path(sys.argv[1]), Path(__file__).parent
sf = lambda z: 1 - NormalDist().cdf(z) if z < 5 else 0.5 * math.erfc(z / math.sqrt(2))
log_sf = lambda z: math.log10(0.5 * math.erfc(z / math.sqrt(2)))
REACH = 6.5                                    # significance at the lower edge, as in the paper figure

def curve(roots, n=260):
    """Share of the toys at or above a value, as (x, log10 share) points; every toy of the last 40."""
    roots = np.sort(np.asarray(roots, float)); total = len(roots)
    grid = np.unique(np.concatenate([np.linspace(0, roots[-1], n), roots[-40:]]))
    share = (total - np.searchsorted(roots, grid, side='left')) / total
    keep = share > 0
    return [[round(float(x), 4), round(math.log10(s), 4)] for x, s in zip(grid[keep], share[keep])]

# ---- null distributions
null = json.load(open(src / 'validation_4_null.json'))
tests = []
for test in null['tests']:
    panel, obs = test['panels'][0], test['panels'][0]['observed']
    roots = panel['sqrt_q']
    inside = max(obs['Z'], obs['sqrt_q']) < REACH
    reach = 1.12 * max([max(r) for r in roots.values()] + ([obs['sqrt_q']] if inside else []))
    xs = np.linspace(0.02, reach, 160)
    tail = panel['tail_model']
    tests.append({
        'test': test['test'], 'n_toys': panel['n_toys'], 'reach': round(reach, 4),
        'null': curve(roots['null']),
        'states': [curve(roots[k], 120) for k in ('scaled_correlations', 'classical_mixture') if k in roots],
        'gauss': [[round(float(x), 4), round(log_sf(x), 4)] for x in xs if log_sf(x) > log_sf(REACH) - 0.3],
        'tail': [[round(float(x), 4), round(log_sf((x - tail['m']) / tail['s']), 4)]
                 for x in np.linspace(tail['fitted_to'], reach, 60)] if tail else [],
        'observed': {'sqrt_q': obs['sqrt_q'], 'Z': obs['Z'], 'source': obs['source'], 'inside': inside,
                     'log_p': log_sf(obs['Z']) if inside else None},
    })
json.dump({'reach': REACH, 'floor': log_sf(REACH), 'tests': tests}, open(out / 'null.json', 'w'))
del null

# ---- the nine products of decay-angle cosines, all classes and years
obs = json.load(open(src / 'summary_7_observables_correlations.json'))
panels = []
for k, name in enumerate(obs['observables']):
    data, fit, var = (np.asarray(obs[key][k][0], float) for key in ('data', 'post', 'data_variance'))
    half = len(data) // 2
    left, right = data[:half][::-1], data[half:]                  # paired in |x|, from the centre out
    vl, vr = var[:half][::-1], var[half:]
    fl, fr = fit[:half][::-1], fit[half:]
    asym = (right - left) / (right + left)
    asym_err = 2 * np.sqrt(left**2 * vr + right**2 * vl) / (right + left)**2
    tl, tr, tvl, tvr = left.sum(), right.sum(), vl.sum(), vr.sum()
    panels.append({
        'axes': name.split('_')[3] + name.split('_')[-1],
        'data': data.round(2).tolist(), 'error': np.sqrt(var).round(2).tolist(), 'fit': fit.round(2).tolist(),
        'asymmetry': asym.round(5).tolist(), 'asymmetry_error': asym_err.round(5).tolist(),
        'asymmetry_fit': ((fr - fl) / (fr + fl)).round(5).tolist(),
        'total': [float((tr - tl) / (tr + tl)), float(2 * math.sqrt(tl**2 * tvr + tr**2 * tvl) / (tr + tl)**2),
                  float((fr.sum() - fl.sum()) / fit.sum())],
        'chi2': obs['chi2'][k][0],
    })
json.dump({'edges': np.linspace(-1, 1, len(panels[0]['data']) + 1).round(3).tolist(), 'panels': panels},
          open(out / 'observables.json', 'w'))

# ---- coefficients and quantities: observed value, statistical and systematic uncertainty, reference
def rows(path):
    groups = []
    for group in json.load(open(src / path))['groups']:
        entries = []
        for row in group['rows']:
            total, stat = row['observed_error'][0], row['observed_statistical'][0]
            entries.append({'name': row['name'], 'value': row['observed'][0], 'stat': stat,
                            'syst': math.sqrt(max(total**2 - stat**2, 0.0)), 'total': total,
                            'reference': row['reference'][0], 'reference_band': row['reference_band'][0],
                            'boundary': row['boundary'],
                            'beyond': row['beyond'], 'nonlinear': row['nonlinear']})
        groups.append({'title': group['title'], 'rows': entries})
    return groups
json.dump({'coefficients': rows('summary_5_spin_coefficients.json'),
           'quantities': rows('summary_5_spin_quantities.json')}, open(out / 'summary.json', 'w'), indent=1)
