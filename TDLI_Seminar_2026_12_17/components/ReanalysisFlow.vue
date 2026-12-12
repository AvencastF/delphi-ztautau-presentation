<script setup>
// The four steps from the DELPHI archive to analysis-ready samples, each with a small drawing and its key number.
defineProps({ step: { type: Number, default: 99 } })
const g = (m, s) => Array.from({ length: 41 }, (_, i) => { const x = i / 40; return `${(x * 70).toFixed(1)},${(44 - 38 * Math.exp(-((x - m) ** 2) / (2 * s * s))).toFixed(1)}` }).join(' ')
const dots = m => [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8].map(x => [x * 70, 44 - 38 * Math.exp(-((x - m) ** 2) / (2 * 0.13 * 0.13))])
</script>

<template>
  <div class="rf">
    <div class="card c1">
      <h4><i>1</i>The archive</h4>
      <svg viewBox="0 0 190 70">
        <g v-for="(y, i) in ['1992', '1993', '1994', '1995']" :key="y" :transform="`translate(${10 + i * 44} 0)`">
          <ellipse cx="18" cy="14" rx="17" ry="6" class="d1" /><path d="M1 14 V46 A17 6 0 0 0 35 46 V14" class="d1" /><path d="M1 30 A17 6 0 0 0 35 30" class="d1 l" />
          <text x="18" y="65" text-anchor="middle" class="t">{{ y }}</text>
        </g>
      </svg>
      <b>2.2 M</b><span>recorded events</span>
      <p>leptonic stream, long DST</p><p>as in the DELPHI <LaTeX formula="\tau" /> analyses</p><p class="r"><a href="https://opendata.cern.ch/">CERN Open Data portal</a></p>
    </div>
    <div class="card c2" :class="{ off: step < 1 }">
      <h4><i>2</i>Simulation</h4>
      <svg viewBox="0 0 190 70">
        <g v-for="(b, i) in ['KKMC + TAUOLA', 'BHWIDE', 'Pythia 8']" :key="b" :transform="`translate(2 ${2 + i * 19})`">
          <rect width="70" height="15" rx="3" class="bx" /><text x="35" y="10.6" text-anchor="middle" class="t g">{{ b }}</text>
        </g>
        <path d="M74 28 h8" class="ar" /><rect x="84" y="13" width="46" height="30" rx="4" class="bx" /><text x="107" y="32" text-anchor="middle" class="t">DELSIM</text>
        <path d="M132 28 h8" class="ar" /><rect x="142" y="13" width="46" height="30" rx="4" class="bx" /><text x="165" y="32" text-anchor="middle" class="t">reco.</text>
        <text x="37" y="68" text-anchor="middle" class="t s">generators</text><text x="107" y="68" text-anchor="middle" class="t s">detector</text><text x="165" y="68" text-anchor="middle" class="t s">original</text>
      </svg>
      <b>16 M</b><span>simulated <LaTeX formula="\tau" /> pairs</span>
      <p><LaTeX formula="\tau,\ \mu,\ e" /> pairs, <LaTeX formula="q\bar q" />, two-photon</p><p>one detector setup per year</p><p class="r"><a href="https://github.com/delphi-fullDST-edm4hep/delphi-sim-pipeline">github: delphi-sim-pipeline</a></p>
    </div>
    <div class="card c3" :class="{ off: step < 2 }">
      <h4><i>3</i>Data format</h4>
      <svg viewBox="0 0 190 70">
        <g transform="translate(18 8)"><path d="M0 0 h30 l10 10 v40 h-40 z" class="f0" /><text x="20" y="34" text-anchor="middle" class="t">ZEBRA</text></g>
        <path d="M68 36 h40" class="ar big" /><path d="M102 30 l8 6 l-8 6" class="ar big" />
        <g transform="translate(120 8)"><path d="M0 0 h42 l10 10 v40 h-52 z" class="f1" /><text x="26" y="34" text-anchor="middle" class="t w">EDM4hep</text></g>
        <text x="38" y="68" text-anchor="middle" class="t s">Fortran, 1990s</text><text x="146" y="68" text-anchor="middle" class="t s">today's tools</text>
      </svg>
      <b>EDM4hep</b><span>data and simulation alike</span>
      <p>generator weights kept</p><p>true <LaTeX formula="\tau" /> spin kept</p><p class="r"><a href="https://arxiv.org/abs/2611.35115">arXiv:2611.35115</a>, <a href="https://arxiv.org/abs/2611.35105">2611.35105</a></p>
    </div>
    <div class="card c4" :class="{ off: step < 3 }">
      <h4><i>4</i>Calibration</h4>
      <svg viewBox="0 0 190 70">
        <g transform="translate(8 6)"><polyline :points="g(0.38, 0.13)" class="mc" /><circle v-for="(d, i) in dots(0.5)" :key="i" :cx="d[0]" :cy="d[1]" r="2.3" class="dt" /><text x="35" y="60" text-anchor="middle" class="t s">before</text></g>
        <path d="M84 30 h18" class="ar big" /><path d="M97 25 l7 5 l-7 5" class="ar big" />
        <g transform="translate(112 6)"><polyline :points="g(0.5, 0.13)" class="mc ok" /><circle v-for="(d, i) in dots(0.5)" :key="i" :cx="d[0]" :cy="d[1]" r="2.3" class="dt" /><text x="35" y="60" text-anchor="middle" class="t s">after</text></g>
      </svg>
      <b>Redone</b><span>by us, on control samples</span>
      <p>tracks, photons, particle ID</p><p>detector-level inputs for ML</p><p>uncertainties enter the fit</p>
    </div>
  </div>
</template>

<style scoped>
.rf { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:16px; }
.card { position:relative; padding:16px 16px 16px; border-radius:9px; background:var(--model-panel); border-top:3px solid var(--ink); transition:opacity .45s; }
.card.off { opacity:.08; }
.card:not(:last-child)::after { content:''; position:absolute; right:-12px; top:50%; border:7px solid transparent; border-left-color:var(--model-muted); transform:translateY(-50%); }
.c2 { border-top-color:var(--task-seg, #2e8b6f); } .c3 { border-top-color:var(--task-cls); } .c4 { border-top-color:var(--model-accent); }
h4 { margin:0 0 14px; display:flex; align-items:baseline; gap:8px; font-size:19px; font-weight:700; color:var(--ink); white-space:nowrap; }
h4 i { font-style:normal; font-size:12px; color:var(--model-muted); }
svg { width:100%; height:auto; display:block; margin-bottom:14px; }
b { display:block; font-size:34px; line-height:1; font-weight:700; letter-spacing:-.03em; color:var(--task-cls); white-space:nowrap; }
.c2 b { color:var(--task-seg, #2e8b6f); } .c4 b { color:var(--model-accent); } .c1 b { color:var(--ink); }
.card > span { display:block; margin:5px 0 12px; font-size:14.5px; font-weight:600; color:var(--model-fg); white-space:nowrap; }
p { margin:0; font-size:13.2px; line-height:1.7; color:var(--model-muted); white-space:nowrap; }
p.r a { color:var(--blue); font-style:italic; text-decoration:none; border-bottom:0; }
.d1 { fill:color-mix(in srgb, var(--ink) 9%, transparent); stroke:var(--ink); stroke-width:1.1; } .d1.l { fill:none; }
.t { font:600 9.5px var(--font); fill:var(--model-fg); } .t.s { font-weight:400; font-size:8.6px; fill:var(--model-muted); } .t.w { fill:#fff; } .t.g { font-size:8.2px; }
p span.ob { display:inline; margin:0; font:inherit; color:inherit; text-decoration:overline; }
.bx { fill:color-mix(in srgb, var(--task-seg, #2e8b6f) 14%, transparent); stroke:var(--task-seg, #2e8b6f); stroke-width:1.1; }
.ar { fill:none; stroke:var(--model-muted); stroke-width:1.4; } .ar.big { stroke-width:2; stroke-linecap:round; stroke-linejoin:round; }
.f0 { fill:color-mix(in srgb, var(--model-muted) 14%, transparent); stroke:var(--model-muted); stroke-width:1.1; } .f1 { fill:var(--task-cls); stroke:var(--task-cls); }
.mc { fill:none; stroke:var(--model-muted); stroke-width:1.8; } .mc.ok { stroke:var(--model-accent); } .dt { fill:var(--ink); }
</style>
