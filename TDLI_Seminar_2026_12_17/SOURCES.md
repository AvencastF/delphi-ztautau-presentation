# SOURCES — slide-by-slide provenance

## 2026-12-11 — 40 slides (35 + 5 backup)

Deck compiled 2026-12-11 on the Mac. Nothing was run on NERSC and no fit was run for this deck. Paths are relative to `/Users/avencastmini/ZtautauLEP`.

Abbreviations:

- **FIT** `final_results/pruned_28_sources_bell_20261210/fit-observed-calibsyst/report.md` and `results.json` (observed pruned 28-source fit, tau_analysis `main-dev` 069e53c; identical to the final `pruned_28_sources` records to 2e-10, `closure_vs_pruned_28.json`). Read 2026-12-11.
- **PLOTS** `final_results/pruned_28_sources_bell_20261210/plots-observed-calibsyst/` (figures with their numbers in `.json`). PNG files in `public/figures/` were rendered from the `.pdf` files with `sips -s format png -Z 2200` on 2026-12-11.
- **STATUS** `docs/STATUS.md` (as of 2026-12-10) and `final_results/README.md`.
- **TOYS** `final_results/pruned_28_sources_bell_20261210/significance_summary.json`, `toys-*/results.json`, `toys-standard/` (standard construction, 2026-12-09/10).
- **LADDER** `docs/IMPROVEMENT_DECOMPOSITION_20261211.md` (expected stat-only fits; `final_results/rho_analyser_study_20261211/`).
- **LIT** `docs/literature/COLLIDER_QIS_RESULTS_REVIEW_20261203.md`, `COLLIDER_QIS_OBSERVED_RESULTS_20261203.md`, `TAU_SDM_LITERATURE_REVIEW_20261203.md`; `docs/CTT_CTN_REFERENCE_20261211.tex`.
- **PPT** `slides/Ztautau_20261208.pptx` (owner's slides of 2026-12-08): sample table, cutflow, pipeline, spin-prior test.
- **SJTU** `~/Personal_Slides/Faculty_Application/SJTU_Seminar_20261216` (owner's deck): EveNet slides, `delphi-data.md`, `delphi-results.md`.
- **MEM** textbook or general knowledge written from memory, not from a project file.

| # | Slide file | Numbers and their source |
|---|---|---|
| 1 | `slides.md` | speaker, affiliation as SJTU cover; date 17 December 2026 from SJTU `delphi-results.md` notes |
| 2 | `overview.md` | 1.48 ± 0.10, 1.47 ± 0.06, 2.64 ± 0.11 FIT (total errors 0.098, 0.057, 0.113); ≫ 5σ, 5.2σ TOYS; 8.3σ FIT (asymptotic) |
| 3 | `ch-question.md` | "a hundred thousand": order of magnitude, LIT (DELPHI EPJC 14 (2000) 585: about 105 000 τ pairs 1990–95); README open point 5 |
| 4 | `why-colliders.md` | LIT review table of 2026-12-03, rows A1 (> 5σ), A2 (5.1σ), A3 (6.7σ high mass), B1 (4.7σ), C7 (CH 5.2σ), C8 (CHSH 3.7σ), D1 (13σ against spontaneous disentanglement); "no lepton-pair measurement": review section "What has not been observed"; owner's LHC study: `docs/REFERENCES.md` (arXiv:2504.01496, JHEP 04 (2026) 190) |
| 5 | `two-qubits.md` | formula: `docs/authoring.md` example / standard; axes: STATUS, CTT note |
| 6 | `sm-state.md` | SM Ref. column of FIT (C_nn 0.769, C_rr −0.768, C_kk 0.997, off-diagonal ≤ 0.012, B_k 0.142/0.141); \|cos Θ\| < 0.5878 FIT |
| 7 | `analysers.md` | lifetime, flight length, branching fractions, analysing powers: MEM (README open point 8) |
| 8 | `neutrino-problem.md` | ALEPH 1.06 ± 0.14, C_TN 0.08 ± 0.14; DELPHI 0.87 ± 0.23: PLOTS `summary_5_spin_quantities` and SJTU; references LIT |
| 9 | `qi-questions.md` | definitions: tau_analysis `spinfit/spin.py` (069e53c) and the 2026-12-10 formula discussion; references MEM/LIT |
| 11 | `lep-delphi.md` | energies 89.4, 91.2, 93.0 GeV, years: SJTU `delphi-data.md`; LEP dates and tunnel: MEM |
| 12 | `rebuild.md` | 2 211 446 events in the leptonic stream, 16 058 000 KKMC τ pairs (MC/data 94), generators, chain: PPT slides 4, 5, 7 |
| 14–17 | `foundation.md`, `evenet-*.md` | SJTU slides and their notes (500 million events, ten processes, 3.33 %, 5.26 %, 3.88 %, 5.58 %, 5×) |
| 18 | `finetune.md` | 16 classes, low-score control category, 16 draws, weight 1/16, spin-insensitive inputs: STATUS decision register, PPT slides 4, 10 |
| 20 | `chain.md` | 37 894 events in the fit = sum of `years_total.data` in PLOTS `summary_2_class_yields.json` |
| 21 | `decays.md` | LADDER section 4 (step 0 table; from the blinded pruned fit) |
| 22 | `prior-test.md` | PPT slide 13 (expected errors KKMC / PY8 SM / PY8 spin off); STATUS "spin-prior test" |
| 23 | `fit.md` | χ² 2555.6, about 2600 bins: STATUS; p = 0.776, spread 0.96–1.04, slopes 0.93–1.05: `final_results/README.md`; 28 sources: STATUS |
| 24 | `datafit.md` | PLOTS `summary_7_observables_correlations` |
| 26 | `result-matrix.md` | FIT coefficient table; total errors = stat ⊕ syst, rounded; largest deviations −1.8σ (B_Bk), −1.6σ (B_An) |
| 27 | `result-ctt.md` | C_TT 0.895 ± 0.050, C_TN 0.005 ± 0.051, SM 0.968 / 0.013 FIT; world average 1.01 ± 0.12 PLOTS (PDG average); D = 0.7936 CTT note; ratios 0.23/0.05, 0.12/0.05 derived |
| 28 | `result-entanglement.md` | W − 1 = 1.483 ± 0.098 (ref 1.534), 0/20 000 toys, √q 15.07; steering 1.468 ± 0.057 (ref 1.475), 8.27σ asymptotic; concurrence 0.741 ± 0.049 FIT/TOYS; Afik et al. 3.6σ and bias 0.16σ: 2026-12-10 discussion |
| 29 | `result-bell.md` | FIT (values, refs 1.765, 1.767, 1.537, 1.766, 2.520); Z = 4.12 (192/10⁷), 5.07 (4/2×10⁷), 5.20 (5/5×10⁷) TOYS; \|C_kk + C_nn\| 4.96σ asymptotic |
| 30 | `result-toys.md` | PLOTS `validation_4_null` (combined four-test figure); ranges 4.89–5.31, 5.04–5.40 TOYS; 5.78 asymptotic FIT |
| 31 | `precision.md` | LADDER section 5 (rows a, b, c, e); ×8.4, ×2.2 |
| 32 | `uncertainties.md` | PLOTS `summary_11_error_breakdown.json` (`groups`, `systematic`, over statistical; "Experimental" and "Identification" groups added in quadrature as particle identification; "Background" and "Branching" likewise); a1 in the ρρ class 30 %: `summary_3_composition.json` |
| 33 | `reading.md` | which test has toys: STATUS section 3 and 4 |
| 34 | `context.md` | LIT review table (A1, A2, A3, B1, C7, C8) |
| 35 | `summary.md` | as above; 10¹² Z at a future Z factory: MEM |
| 37 | `b-quantities.md` | PLOTS `summary_5_spin_quantities`; magic 0.193 ± 0.084, 2.29σ FIT |
| 38 | `b-coefficients.md` | PLOTS `summary_5_spin_coefficients` |
| 39 | `b-definitions.md` | as slide 9; CTT note |
| 40 | `b-pulls.md` | PLOTS `validation_2_pulls` (redrawn 2026-12-10 with steering and all Bell rows); means +0.175/+0.151 (B_k), +0.213 (steering): `final_results/README.md` and the 2026-12-10 pull check |
