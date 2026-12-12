# TDLI_Seminar_2026_12_17 — From a foundation model to the quantum state of τ pairs (TDLI seminar, 2026-12-17)

> Seminar deck for the Tsung-Dao Lee Institute. Audience: professors, mostly not collider physicists, many theorists.
> First public showing of the **observed** results of the DELPHI τ-pair spin-density-matrix measurement
> (preliminary, paper in preparation). Built 2026-12-11. **Not listed on the landing page, not published, nothing committed.**

## Owner decisions recorded in this deck

- **2026-12-11 — purpose.** One deck for the TDLI seminar, "from Foundation Model to Ztautau", the heavy part being Ztautau; do not assume the audience knows LEP or colliders.
- **2026-12-11 — look and language.** Same style, layout, format, language and phrasing as `~/Personal_Slides/Faculty_Application/SJTU_Seminar_20261216`, but the deck lives in this repository. Hence the `faculty` look is brought in as deck-local files (see "Look" below) instead of the repository's default dark style, and citations follow the SJTU deck (links in the subtitle or one italic line at the bottom) instead of a "Source:" footer on every slide. Provenance of every number is in `SOURCES.md`.
- **2026-12-11 — length.** 60 minutes, about 30 slides: 35 slides in the main body (cover, 5 section pages, 29 content pages) and 5 backup slides.
- **2026-12-11 — Bell results.** Fixed-axis expressions and the best-axes (optimal) CHSH shown side by side on one slide; no single headline number.
- **2026-12-11 — caveats.** One honest slide (`slides/reading.md`). This is a measurement: do not describe the result as "outside the physical region"; everything is within its uncertainty.
- **Standing rule (2026-12-10).** Results are given for: witness, steering (3 settings), the three fixed-axis Bell expressions and their mean, optimal CHSH, C_TT, C_TN, magic. All ten are on the slides (magic in the backup).

## Run

```bash
cd /Users/avencastmini/ZtautauLEP/slides
npm run dev -- TDLI_Seminar_2026_12_17 --port 3033
npm run build -- TDLI_Seminar_2026_12_17
```

Speaker notes are in every slide file (HTML comment, `[click]` markers), in presenter view.

## Look

The generator's headmatter is kept (default theme, `slidev-addon-ztautau`, hash routing, 980 px canvas) with `colorSchema: light`.
Copied from the SJTU deck on 2026-12-11 and kept local to this deck:

| Path | Origin |
|---|---|
| `layouts/faculty-{cover,chapter,result}.vue` | `Faculty_Application/shared/theme/layouts/` |
| `layouts/{model,listed}.vue` | `SJTU_Seminar_20261216/layouts/` |
| `styles/tokens.css`, `styles/faculty.css` | `shared/theme/tokens.css` (without its font face; DM Sans comes from `shared/brand/fonts.css`), `shared/theme/styles/index.css` |
| `styles/deck.css` | `SJTU_Seminar_20261216/style.css` + the additions of this deck (bottom of the file) |
| `setup/main.ts`, `setup/apply-palette.js` | `shared/theme/` (palette preview with `?palette=`) |
| `components/EveNet{Mark,Architecture,Heads}.vue`, `NeutrinoInference.vue`, `QePrecision.vue`, `DelphiScene.vue` | `SJTU_Seminar_20261216/components/` |
| `slides/evenet-{architecture,heads-generative,neutrinos}.md` | same deck; titles and notes adapted |
| `public/evenet/`, `public/evenet-logo-color.svg`, `public/licenses/` | same deck |

New for this deck: `components/{TauPairArt,TauAxes,SpinMatrix,StateHierarchy,Tracks,Chain,Ladder}.vue` (numbers are passed in by the slides) and all other slides. Figures in `public/figures/*.png` are renders of the PDF figures of the final fit (see `SOURCES.md`); they are not redrawn here.

## Outline

| # | File | Title |
|---|---|---|
| 1 | `slides.md` | cover |
| 2 | `overview.md` | What I will show today |
| 3–9 | `ch-question`, `why-colliders`, `two-qubits`, `sm-state`, `analysers`, `neutrino-problem`, `qi-questions` | Part 1 · The question |
| 10–12 | `ch-data`, `lep-delphi`, `rebuild` | Part 2 · The data |
| 13–18 | `ch-model`, `foundation`, `evenet-architecture`, `evenet-heads-generative`, `evenet-neutrinos`, `finetune` | Part 3 · The model |
| 19–24 | `ch-measurement`, `chain`, `decays`, `prior-test`, `fit`, `datafit` | Part 4 · The measurement |
| 25–32 | `ch-results`, `result-matrix`, `result-ctt`, `result-entanglement`, `result-bell`, `result-toys`, `precision`, `uncertainties` | Part 5 · The results |
| 33–35 | `reading`, `context`, `summary` | interpretation, context, summary |
| 36–40 | `backup`, `b-quantities`, `b-coefficients`, `b-definitions`, `b-pulls` | backup |

## Display conventions

- Results as value ± total uncertainty (statistical ⊕ systematic) unless both are written; total uncertainties rounded to two decimals on the result slides.
- Significances: "toys" = from pseudo-experiments (count in the caption); "from the fit" = asymptotic √q of the fit record.
- "Standard Model reference" = SM Ref. of the analysis (KKMC simulation); "expected" = Exp.; everything else on the result slides is Obs.
- The sealed blinded point is not used anywhere.

## Open points for the owner (before the talk)

1. **"First" claims** (slides 28, 29, 34, 35): "first observation of steering above 5σ at a collider", "first Bell-nonlocal state / first such results for a pair of leptons". Wording follows the 2026-12-10 discussion; a fresh literature check before the talk is advisable.
2. **Acknowledgements and collaborators.** No names or institutions are on the slides (the notes of slide 12 say "I will name my colleagues at the end"); add a line or a slide, or change that sentence.
3. **Blinding history** is not described (the analysis was unblinded once on 2026-11-24 and re-blinded for one cut). The deck only says that the fit is validated on pseudo-experiments.
4. **Slide 30, witness panel**: the label "Obs. Z = 15.1 (asymptotic)" touches the axis numbers in the source figure (known since 2026-12-10); needs a redraw of the figure to fix.
5. **Slide 3**: "produced a hundred thousand times" is an order of magnitude for the τ pairs recorded by DELPHI (DELPHI quotes about 105 000 for 1990–95); our own produced-pair count is not in the status file.
6. **Slide 27**: DELPHI 1997 is shown as 0.87 ± 0.23 as in the SJTU deck (published 0.87 ± 0.20 stat, +0.10/−0.12 syst); the C_TN sign convention against ALEPH is still unchecked.
7. **Slide 32**: "about 10⁵ times more Z bosons" at a future Z factory assumes 10¹² Z against the few million of one LEP experiment; not a project number.
8. **Slide 7**: branching fractions (11 %, 25 %, 35 %) and analysing powers are textbook values written from memory, rounded.

## Review round, 2026-12-12

An independent review (listener, evidence, look) was applied: order is now
two-qubits, SM state, quantum statements, analysers, neutrinos; the architecture
slide and three new slides (expected and observed significances, injection
linearity, full precision ladder) are in the backup. Still open for the owner:
the Afik et al. PRD 113 (2026) 096015 citation (3.6σ) is not in the project
literature notes and must be checked against the paper; acknowledgements slide
and the speaker's own role; whether a "not a DELPHI collaboration result"
statement is needed; injection slopes now quoted from validation_3_linearity.json (0.97–1.05 for the
correlations, 0.88–1.03 for the polarisations); the 0.96–1.04 spread is from the
12-08 toy construction; slide numbers in the open points above predate the
reorder; notes are about 7,500 words, long for 45 minutes; Obs. systematic errors in the two summary figures differ by 0.001
from report.md.

## Owner answers and redrawn figures, 2026-12-12

- Afik et al., PRD 113 (2026) 096015 (arXiv:2602.15115) checked against the arXiv text: reanalysis of
  CMS spin-density-matrix measurements; steering 3.6σ in one bin ("first evidence for steerability").
- Owner: the analysis is on DELPHI open data and is not a DELPHI collaboration result (stated on the
  overview, the thank-you slide and in the notes); the speaker is the project leader; the names on
  the thank-you slide are placeholders (XXX) for the owner to fill in; the talk length is not a concern.
- Overview: the Bell box shows the fixed-axes (5.1σ, mean) and best-axes (5.2σ) results at one size.
- Three figures are drawn in the deck from the saved plot numbers: `components/NullCurves.vue`,
  `ObservablePanels.vue`, `FitSummary.vue`, with `data/*.json` made by `data/make_data.py`
  (argument: the `plots-observed-calibsyst` folder). Systematic uncertainties there are the observed
  total minus the observed statistical one in quadrature, and agree with `report.md`.
- Team (owner's list, 2026-12-12): dimmed line of names on the cover (`team:` in the headmatter of `slides.md`), full list with institutes on the thank-you slide. "Thanks to" still has XXX placeholders.
- Subtitles (owner, 2026-12-12): short and only where needed. 27 of 38 content slides have none; the rest carry one short line. Legends, references and provenance sit in the body as notes or source lines.
- Slides 4–8 reworked (owner, 2026-12-12): table-top versus collider comparison; two-qubit examples; the
  Standard Model matrix as a function of the scattering angle (`AngleFactor.vue`), with the simulated
  reference numbers and KKMC only on the result slide; criteria with their references; analysing power
  as an animated figure (`AnalyserDemo.vue`, still in export). The tree-level form diag(D, −D, 1) and
  the three functions of D on slide 7 are my derivation from the definitions in the deck; they reproduce
  the reference values (1.53, 1.48, 2.52) for D·C_TT = 0.768.

## Part 1 reordered, 2026-12-12

Owner asked to follow the talks of the 2024 Pittsburgh workshop "Exploring Quantum Mechanics in High Energy Physics" (indico.global/event/806; read: Afik, Howarth, Barr, Fabbri). Their order: the particle, its decay as a spin analyser, the angular distribution, then the quantum-information criteria. Part 1 now runs: tau-lepton (new), analysers, spin-correlation (new), two-qubits, sm-state, qi-questions, why-colliders, landscape, neutrino-problem. Titles are plain topic names. The distribution on the spin-correlation slide is the textbook form with the deck's sign convention (1 + kappa cos theta); tau properties are PDG values quoted from memory, to be checked.

## Part 2 rewritten, 2026-12-12

Owner asked to follow the Electron-Positron Alliance talks (ee-alliance.org/home/talk; read: J. Zhang Hard Probes 2026 and QCD@LHC 2025, Y. Chen SQM 2026, C. Mo ICHEP 2026). Their order: LEP, the DELPHI detector, the DELPHI open data (release, restored simulation, thanks), then the reanalysis. Part 2 now: lep-delphi (with DelphiLayers), open-data (new), rebuild. Release date (August 2024), the DELSIM statement, the technical note arXiv:2510.18762 and the names thanked are taken from those talks. Detector layer order, the 1.2 T field and "about 4 million Z decays each" are from memory, to be checked.

## Data sample, selection and control plots added, 2026-12-12

Three slides added around "The reanalysis" (owner request): `data-sample.md` (luminosity per year and
energy point, good-run list; numbers from PROJECT_GUIDE 2026-11-16 and the 8 December update),
`selection.md` (object and event selection, cutflow chart; numbers from the 8 December update) and
`presel-plots.md` (two data/simulation plots copied from `artifacts/selection-r7-calib-20261201`:
r7 selection, calibration constants of 1 December, not the final r8 constants).

## Part 4 rebuilt, 2026-12-12

Order: chain, decays ("Where the spin information is"), fit (forward folding), fit-calibration (label
factors measured in the fit), then three checks: prior-test, toys (new, linearity figure from the backup),
datafit. Numbers on `fit.md` and `fit-calibration.md` are from the fit slides of the 8 December update
(2163 + 441 bins, reweighting example, label-factor table, pi0 factors).
