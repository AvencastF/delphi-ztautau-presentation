<script setup>
// How a tau decay analyses the tau spin: the pion decay drawn in the tau rest frame, and the decay-angle
// distribution (1 + kappa cos theta) / 2 for the analysers of the talk.
defineProps({ step: { type: Number, default: 99 } })
const X = c => 40 + (c + 1) * 85, Y = p => 150 - p * 120
const lines = [
  { k: 1, name: 'π, full ρ', v: 'κ = 1', cls: 'a', at: 1 },
  { k: 0.46, name: 'ρ direction', v: '0.46', cls: 'b', at: 2 },
  { k: 0.33, name: 'lepton', v: '0.33', cls: 'c', at: 3 },
]
</script>

<template>
  <div class="sa">
    <div class="pan">
      <h4>τ⁻ → π⁻ν, in the τ rest frame</h4>
      <svg viewBox="0 0 180 176">
        <defs>
          <marker id="sa-h" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" orient="auto"><path d="M0 0 10 5 0 10z" fill="context-stroke" /></marker>
        </defs>
        <line x1="96" y1="88" x2="96" y2="18" class="pi" marker-end="url(#sa-h)" />
        <line x1="96" y1="88" x2="96" y2="160" class="nu" marker-end="url(#sa-h)" />
        <circle cx="96" cy="88" r="13" class="tau" /><text x="96" y="93" text-anchor="middle" class="tt">τ⁻</text>
        <line x1="56" y1="108" x2="56" y2="70" class="spin" marker-end="url(#sa-h)" /><text x="56" y="124" text-anchor="middle" class="sl">τ spin</text>
        <line x1="124" y1="152" x2="124" y2="126" class="spin s2" marker-end="url(#sa-h)" /><text x="132" y="144" class="sl">ν spin</text>
        <text x="108" y="30" class="pl">π⁻</text><text x="84" y="160" text-anchor="end" class="nl">ν</text>
      </svg>
    </div>
    <div class="pan">
      <h4>Where the decay product goes</h4>
      <svg viewBox="0 0 330 190">
        <line x1="40" x2="210" y1="150" y2="150" class="ax" /><line x1="40" x2="40" y1="24" y2="150" class="ax" />
        <line :x1="X(-1)" :x2="X(1)" :y1="Y(0.5)" :y2="Y(0.5)" class="flat" /><text :x="X(1) + 8" :y="Y(0.5) + 4" class="fl" dy="12">no spin: flat</text>
        <g v-for="l in lines" :key="l.name" :class="['ln', l.cls, { off: step < l.at }]">
          <line :x1="X(-1)" :x2="X(1)" :y1="Y((1 - l.k) / 2)" :y2="Y((1 + l.k) / 2)" />
          <text :x="X(1) + 8" :y="Y((1 + l.k) / 2) + (l.k === 0.33 ? 10 : l.k === 0.46 ? -3 : 4)">{{ l.name }}: {{ l.v }}</text>
        </g>
        <text :x="X(-1)" y="166" text-anchor="middle" class="tk">−1</text><text :x="X(0)" y="166" text-anchor="middle" class="tk">0</text><text :x="X(1)" y="166" text-anchor="middle" class="tk">+1</text>
        <text :x="X(-1)" y="182" text-anchor="middle" class="fl">against the spin</text><text :x="X(1)" y="182" text-anchor="middle" class="fl">along the spin</text>
        <text :x="X(0)" y="182" text-anchor="middle" class="tk i">cos θ</text>
        <text x="34" y="18" class="fl">probability</text>
      </svg>
      <p>a steeper line tells more about the spin</p>
    </div>
    <ol>
      <li>the neutrino is left-handed: its spin points against its motion</li>
      <li>it carries the τ spin, so it flies against the τ spin</li>
      <li>the pion flies <b>along the τ spin</b>; for the τ⁺, against it</li>
    </ol>
  </div>
</template>

<style scoped>
.sa { display:grid; grid-template-columns:minmax(0, .62fr) minmax(0, 1fr); gap:12px; }
.sa ol { grid-column:1 / -1; margin:0; padding-left:22px; } .sa li { white-space:nowrap; font-size:14px; line-height:1.5; color:var(--model-fg); } .sa li b { color:var(--task-cls); }
.pan { padding:10px 12px 10px; border-radius:8px; background:var(--model-panel); }
.pan h4 { margin:0 0 2px; white-space:nowrap; font-size:11.5px; font-weight:700; color:var(--model-muted); }
.pan svg { width:100%; height:auto; display:block; }
.pan ol { margin:2px 0 0; padding-left:18px; } .pan li { white-space:nowrap; font-size:12.2px; line-height:1.5; color:var(--model-fg); } .pan li b { color:var(--task-cls); }
.pan p { margin:2px 0 0; text-align:center; white-space:nowrap; font-size:12.5px; font-style:italic; color:var(--model-muted); }
.pi { stroke:var(--task-cls); stroke-width:3.2; } .nu { stroke:var(--model-muted); stroke-width:1.8; stroke-dasharray:4 4; }
.tau { fill:var(--model-panel); stroke:var(--ink); stroke-width:1.8; } .tt { font:italic 700 11px var(--font); fill:var(--ink); }
.spin { stroke:var(--model-accent); stroke-width:3.4; } .spin.s2 { stroke-width:2.4; }
.sl { font:600 11px var(--font); fill:var(--model-accent); } .pl { font:italic 700 15px var(--font); fill:var(--task-cls); } .nl { font:italic 400 14px var(--font); fill:var(--model-muted); }
.ax { stroke:var(--model-fg); stroke-width:1.1; } .flat { stroke:var(--model-muted); stroke-width:1; stroke-dasharray:3 4; }
.fl { font:400 10px var(--font); fill:var(--model-muted); } .tk { font:400 10.5px var(--font); fill:var(--model-fg); } .tk.i { font-style:italic; }
.ln { transition:opacity .45s; } .ln.off { opacity:0; }
.ln line { stroke-width:2.8; } .ln text { font:700 11px var(--font); }
.ln.a line { stroke:var(--task-cls); } .ln.a text { fill:var(--task-cls); }
.ln.b line { stroke:var(--model-accent); } .ln.b text { fill:var(--model-accent); }
.ln.c line { stroke:var(--model-muted); } .ln.c text { fill:var(--model-muted); }
</style>
