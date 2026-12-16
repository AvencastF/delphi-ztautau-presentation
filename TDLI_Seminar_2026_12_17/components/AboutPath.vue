<script setup>
const base = import.meta.env.BASE_URL
// Speaker profile: a thin timeline from 2012 (SJTU, the year of the Higgs discovery) to today, and the publications by theme.
// Facts from the CV. Adapted from the faculty-seminar deck (Personal_Slides/Faculty_Application).
const X = y => 24 + (y - 2012) / 15 * 892
const spans = [
  { a: 2012.7, b: 2016.5, t: 'B.Sc. in physics, SJTU', w: 'in the particle physics group from 2013', home: true, logos: [['sjtu', 22]] },
  { a: 2016.7, b: 2018.4, t: 'M.Sc., Columbia', w: 'financial engineering', logos: [['columbia', 125]] },
  { a: 2019.7, b: 2024.2, t: 'Ph.D., jointly supervised', w: 'SJTU and Université Paris Cité (APC)', home: true, logos: [['sjtu', 22], ['paris-cite', 72]] },
  { a: 2024.4, b: 2027, t: 'Postdoctoral scholar', w: 'University of Washington', open: true, logos: [['uw', 97]] },
]
// Every paper, by theme: reference, title, my role. From the CV.
const themes = [
  [{ h: 'AI and foundation models', rows: [
    ['Nat. Mach. Intell. 8 (2026) 1682', 'Foundation model for particle collision data analysis', 'project lead · corresponding author'],
    ['arXiv:2612.19233', 'EveAgent: agentic AI for automated foundation-model analysis', 'co-author'],
    ['NeurIPS 2025 (Datasets and Benchmarks)', 'FAIR Universe HiggsML Uncertainty Dataset and Competition', 'co-organiser'],
    ['arXiv:2604.14451', 'FAIR Universe Weak Lensing ML Uncertainty Challenge', 'co-organiser'] ] },
   { h: 'New experiments', rows: [
    ['Front. Phys. 21 (2026) 056202', 'Long-lived particles at future lepton colliders with deep learning', 'co-first author'],
    ['Sci. China PMA 66 (2023) 211062', 'Light dark matter search with the DarkSHINE experiment', 'co-first author'],
    ['arXiv:2604.10257', 'DREAMuS: dark matter research with an advanced muon source', 'co-author'] ] }],
  [{ h: 'Higgs boson pairs in ATLAS', rows: [
    ['JHEP 08 (2024) 164', 'Higgs pairs in final states with leptons, taus and photons', 'co-author · primary analyst, note editor'],
    ['arXiv:2607.26879', 'Higgs pairs in bb̄τ⁺τ⁻, Run 2 + partial Run 3', 'co-author · ML coordinator'],
    ['Phys. Rev. D 110 (2024) 032012', 'Higgs pairs in bb̄τ⁺τ⁻, full Run 2', 'co-author · MVA lead'],
    ['Phys. Rev. Lett. 133 (2024) 101801', 'Combination of searches for Higgs boson pair production', 'co-author · bb̄ττ + multilepton'],
    ['Phys. Lett. B 843 (2023) 137745', 'Higgs self-coupling from single- and double-Higgs production', 'co-author · combination workspace'] ] },
   { h: 'Quantum information at colliders', rows: [
    ['JHEP 04 (2026) 190', 'Entanglement and Bell nonlocality in τ⁺τ⁻ at the LHC with ML neutrino reconstruction', 'co-first author'],
    ['Eur. Phys. J. Plus 140 (2025) 855', 'Quantum information meets high-energy physics', 'community white paper · co-author'] ] }],
]
</script>

<template>
  <div class="about">
    <svg viewBox="0 0 940 132">
      <line class="axis" :x1="X(2012)" :x2="X(2027)" y1="74" y2="74" />
      <g v-for="y in 15" :key="y"><line class="yr" :x1="X(2011 + y)" :x2="X(2011 + y)" y1="70" y2="78" /><text v-if="y % 2" class="yl" :x="X(2011 + y)" y="94" text-anchor="middle">{{ 2011 + y }}</text></g>
      <g v-for="(s, i) in spans" :key="s.t" class="span" :class="{ home: s.home }" :style="{ animationDelay: i * .35 + .3 + 's' }">
        <line class="seg" :x1="X(s.a)" :x2="X(s.b)" y1="74" y2="74" />
        <circle :cx="X(s.a)" cy="74" r="4.5" /><circle v-if="!s.open" :cx="X(s.b)" cy="74" r="2.5" />
        <image v-for="([n, w], j) in s.logos" :key="n" :href="`${base}logos/${n}.svg`" :x="X(s.a) + (j ? s.logos[0][1] + 10 : 0)" :y="n === 'sjtu' ? 2 : 4" :width="w" :height="n === 'sjtu' ? 22 : 19" preserveAspectRatio="xMinYMid meet" />
        <text class="t" :x="X(s.a)" y="44">{{ s.t }}</text><text class="w" :x="X(s.a)" y="60">{{ s.w }}</text>
      </g>
      <line class="back" :x1="X(2018.9)" :x2="X(2019.7)" y1="74" y2="74" />
      <line class="backtick" :x1="X(2018.9)" :x2="X(2018.9)" y1="74" y2="108" />
      <text class="backl" :x="X(2018.9) + 8" y="118">late 2018: back to physics, at SJTU</text>
      <g class="higgs">
        <line :x1="X(2012.5)" :x2="X(2012.5)" y1="74" y2="112" />
        <circle :cx="X(2012.5)" cy="74" r="6.5" /><circle class="ring" :cx="X(2012.5)" cy="74" r="6.5" />
        <text :x="X(2012.5) + 10" y="118">4 July 2012: the Higgs boson is discovered</text>
      </g>
    </svg>
    <div class="pub-panel">
      <h5>Publications <span>9 journal papers · NeurIPS 2025 · 4 preprints</span><em>this talk: the τ-pair spin density matrix in DELPHI open data, in preparation</em></h5>
      <div class="pub-cols">
        <div v-for="(col, i) in themes" :key="i">
          <section v-for="t in col" :key="t.h">
            <h6>{{ t.h }}</h6>
            <div v-for="[j, title, role] in t.rows" :key="j" class="pub"><div><b>{{ j }}</b><i>{{ role }}</i></div><span>{{ title }}</span></div>
          </section>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.about { --mine: var(--blue); }
svg { display:block; width:100%; height:auto; overflow:visible; }
text { font-family:inherit; }
.axis { stroke:var(--model-line); stroke-width:1.2; }
.yr { stroke:var(--model-muted); stroke-width:.8; } .yl { font-size:10.5px; fill:var(--model-muted); }
.span { animation:in .6s both; }
.seg { stroke:var(--model-fg); stroke-width:2; } .span circle { fill:var(--model-fg); }
.span.home .seg { stroke:var(--model-accent); } .span.home circle { fill:var(--model-accent); }
.t { font-size:14.5px; font-weight:700; fill:var(--model-fg); } .home .t { fill:var(--model-accent); }
.w { font-size:12px; fill:var(--model-muted); }
.back { stroke:var(--model-accent); stroke-width:2; stroke-dasharray:3 3; }
.backtick { stroke:var(--model-accent); stroke-width:1; stroke-dasharray:2 3; } .backl { font-size:13px; font-weight:700; fill:var(--model-accent); }
.higgs line { stroke:var(--brass); stroke-width:1; stroke-dasharray:2 3; }
.higgs circle { fill:var(--brass); stroke:var(--paper); stroke-width:2; }
.higgs .ring { fill:none; stroke:var(--brass); stroke-width:1.2; transform-box:fill-box; transform-origin:center; animation:pulse 2.6s ease-out infinite; }
.higgs text { font-size:13px; font-weight:700; fill:var(--brass); }
.about .pub-panel { margin-top:2px; padding:5px 14px 5px; border:1.8px solid var(--mine); border-radius:9px; background:color-mix(in srgb, var(--mine) 5%, transparent); animation:in .5s both; }
.about .pub-panel h5 { margin:0 0 3px; padding-bottom:3px; font-size:13px; color:var(--mine); border-bottom:1px solid color-mix(in srgb, var(--mine) 40%, transparent); }
.about .pub-panel h5 span { margin-left:10px; font-size:11px; font-weight:500; letter-spacing:.02em; text-transform:none; color:var(--model-muted); }
.pub-cols { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:0 28px; }
.about .pub-panel h5 { display:flex; align-items:baseline; }
.about .pub-panel h5 em { margin-left:auto; font-style:italic; font-size:10.5px; font-weight:500; letter-spacing:0; text-transform:none; color:var(--model-muted); }
.about .pub-panel h6 { margin:4px 0 2px; padding:2px 8px; border-left:3px solid var(--mine); background:color-mix(in srgb, var(--model-fg) 9%, transparent); font-size:11.5px; line-height:15px; font-weight:750; letter-spacing:.06em; text-transform:uppercase; color:var(--model-fg); }
.pub { margin:0 0 1px; }
.pub > div { display:flex; justify-content:space-between; align-items:baseline; gap:8px; line-height:15px; }
.pub b { font-size:12.5px; font-weight:750; color:var(--model-fg); white-space:nowrap; }
.pub i { font-style:normal; font-size:9.5px; font-weight:750; letter-spacing:.04em; text-transform:uppercase; color:var(--mine); white-space:nowrap; }
.pub > span { display:block; font-size:10.5px; line-height:11.5px; color:var(--model-muted); white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
@keyframes in { from { opacity:0; transform:translateY(6px); } }
@keyframes pulse { from { transform:scale(1); opacity:.9; } to { transform:scale(2.6); opacity:0; } }
</style>
