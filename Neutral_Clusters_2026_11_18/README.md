# The neutral cluster problem in DELPHI Z → ττ (internal note, 18 November 2026)

Internal note (living document: every new observation is added), 133 slides, on the "neutral cluster problem" found on 17 and 18 November 2026: the visible tau-pair mass excess, its localisation in non-photon neutrals, their detector origin, the DELPHI and LEP literature, the noise measurement in muon pairs, the neutral-selection variants and their cost on π, ρ and K0L, the cone scan of options B and C, the implementation, closure and full run with B20, the cost terms in pictures, the owner's decision for C20, ML on the new inputs (classifier and neutrino model), a related muon study, preparing C for production (single list, audit, photon codes 56–58, shower sums, classic purity), conclusions for the owner's three questions, the EveNet inputs, the object-definition proposal and its status. Status-report style (`st pres` layouts of the shared addon), default theme, `slidev-addon-ztautau`, one deck-local stylesheet (`styles/local.css`, smaller titles for long finding-style titles). No deck-local components.

```bash
cd /Users/avencastmini/ZtautauLEP/slides
npm run dev -- Neutral_Clusters_2026_11_18
npm run build -- Neutral_Clusters_2026_11_18
npm run export -- Neutral_Clusters_2026_11_18 --wait 1000   # writes Neutral_Clusters_2026_11_18/Neutral_Clusters_2026_11_18.pdf
cd Neutral_Clusters_2026_11_18
/Users/avencastmini/miniforge3/bin/python data/make_figures.py   # regenerate figures from the study CSVs
/Users/avencastmini/miniforge3/bin/python data/checks.py          # number, word and notation checks
```

## Story

1–4 cover, summary, outline, terms · 5–6 motivation and today's definition · 7–11 localisation · 12–15 detector origin · 16–22 references · 23–28 noise in muon pairs · 29–33 variants · 34–41 cost on signal · 42–56 cone scan (18 November) · 57–69 implementation, closure and full run · 70–76 cost terms in pictures (now, B20, C20) · 77–78 decision C20 and its status · 79–91 preparing C for production (design, implementation, audit, codes, shower sums, purity, census of non-accepted particles, decisions) · 92–106 C20 full run, nominal and ML inputs · 107–119 ML on the new inputs (117–118 neutrino model) · 120–121 related: muon chambers and HPC link · 122–124 conclusions · 125 EveNet inputs · 126–129 proposal, options, validation, questions · 130–133 status, open items, lepton-pair note, provenance.

### Adding a section (living note)

Owner decision 2026-11-18: the deck is a living note. Append a new evidence section as a block of `slides/<prefix>-*.md` files inserted in `slides.md` after the last evidence section (currently after `rel-muon-chambers.md`, before the conclusions `concl-*.md`; update the conclusions too); then update the summary (slide 2), outline (3), options, validation, questions, status table, open items and provenance slides, add the figure functions to `data/make_figures.py`, the number checks to `data/checks.py`, and a new dated section to `SOURCES.md`. Fix cross-references written as "slide N" (grep for them).

## Owner decisions recorded in this deck

- 2026-11-18: C20 is the nominal neutral definition (tau_analysis 15c42f0); the every-neutral configuration is kept as a systematic variation.

- 2026-11-18: neutral definition C, 20 degree cone ("From here, I think it's super clear. Let's use C."); K0L energy loss not counted as a signal cost ("we don't care about Kaon"). Supersedes the coordinator's B20 candidate. Not yet run in full; code default unchanged.

## Owner instructions and rules for this deck (2026-11-18)

- Owner request: "make a slidev deck, as internal note, to illustrate this neutral cluster problem ... say it in a detailed way, more reference, more plots, more numbers, more tables". HEP style, evidence on every claim.
- Earlier owner feedback on decks: readable figures (no tiny multi-panel images), uncertainties shown, titles must not overstate.
- Owner baseline (2026-11-17): a neutral redefinition must not degrade signal, especially π and ρ.
- Nothing is adopted or validated; slides say so. Simulation-only results carry the `sim` tag on the slide.
- Word limit: 70 words of body text per slide as in the repository default, checked by `data/checks.py`; the reference list (slide 22) and the cover are exempt.
- LaTeX for all symbols; copied figures keep their own labels. No em-dashes or arrows in prose (checked).
- Display precision: see SOURCES.md.

## Provenance

[SOURCES.md](SOURCES.md): per-slide sources, figure hashes, derived values, and the disagreements between tables, guide and brief.

## TODO / gaps

1. Resolved 2026-11-18 by the cone scan (slide 33 now shows the re-selected χ²).
2. The literature statements are the reference survey's reading; they were not re-checked against the PDFs for this deck. Z. Phys. C67, EPJ C16, NPB 417, DELPHI 98-160 and the HACCOR/HACFIX write-ups were not accessed by the survey.
3. Per-bin histograms of the variants and the cone scan are not in CSV form, so slides 33, 41 and 51 use the study PNGs unmodified.
4. The data error bars on the redrawn origin and muon-pair rate figures are derived from counts (rate / sqrt(count)); the tables' own ratio errors are used everywhere else.
5. Not visually checked: figure enlargement dialogs, presenter and overview routes. Checked: all 133 slides at 1470 × 827 from the built `dist/` (screenshots under `../output/playwright/neutral-clusters/`), automatic overflow scan.
6. Listing on the landing page requires a separate request.
7. Export: the default `npm run export` (`--wait-until none`) produced a PDF with eight pages duplicated and eight slides missing on 2026-11-18 (the page was captured before navigation finished). `--wait 1000` gave 51 pages in the correct order (checked page by page against `slides.md`).
8. Cone scan (2026-11-18): the pass/fail criteria P1–P7 are proposals written into the scan script, not owner decisions; the B20 versus C20 choice is open. The polarimeter proxy tests the energy split only, not a polarisation fit. Entering events are estimated, not counted. Per-year and barrel/forward splits of the cone scan exist in S4 but are not shown.
9. Full run (2026-11-18): closure job 61502662 is recorded in the guide only (no local output). The full-run plot folders hold no per-bin numbers, so before/after histograms are copied production SVGs. The chi2 comparison table double counts views (slide 68). The 1993 89.4 GeV visible-mass change is not understood. No ML or spin-observable test exists for B20.
10. Preparing C (2026-11-18): the single-list implementation and the audit fixes are in progress, local and uncommitted; the deck claims none as done. The audit has no report file, only the guide entry. The photon-code tau MC rate is unknown (no Z_tautau in the local skim), the DSTANA Fortran was not re-read, and the 1994 Z_mumu 3.8 % is not investigated. S0 or S1: decided S0 by the owner on 2026-11-18.
11. Implementation and census (2026-11-18, seventh version): the "34 non-objects in 12 rows" evidence comes from the coordinator and is not in a local file; the census samples are small (3,761 data events, 800 Z_tautau per year), MC is Z_tautau only, V0 legs not checked, and no link to the ML disagreement is shown.
12. C20 full run (2026-11-18, eighth version): closure against the scan skipped by the owner; the composed figures are copied (no per-bin numbers stored); the p_rad 1994 bin contents are quoted from the guide; the rho pi0 pass used a substitute leg table, not model C, and did not evaluate the polarimeter vector; the joint fit was not rerun; ML converters do not yet read v2 files.
13. Nominal and ML inputs (2026-11-18, ninth version): the nominal launcher is not yet exercised inside an allocation; the EveNet-Align converter change is local and uncommitted; reconversion, prediction and retraining not done; the converter's sub-GeV neutral rule on v2 is an open owner choice.
14. ML on the new inputs (2026-11-19, tenth version): one seed; summary globals, discrete transforms and one-hots changed together; the C20 validation-loss curve is complete only to epoch 12 locally and the c20sum curve exists only as guide values; neutrino model added in the eleventh version; muon tag-and-probe shown as a related result only.
15. Neutrino model (2026-11-19, eleventh version): training facts come only from the guide (no local training log); one seed; both runs cut by the 4 h time limit (93 and 94 of 200 epochs); comparison against the 2026-11-09 reference with other inputs and an older evaluator, not a controlled test; evaluation job ID not recorded; spin check and joint fit rerun not done.
