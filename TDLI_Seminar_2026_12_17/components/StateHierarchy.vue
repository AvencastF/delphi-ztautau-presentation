<script setup>
// Nested classes of two-qubit states and the criterion used for each. The measured values appear with `results`.
defineProps({ step: { type: Number, default: 99 }, results: { type: Boolean, default: false } })
const levels = [
  { name: 'Entangled', what: 'not a mixture of product states', short: 'not a product-state mixture', f: 'C_{kk}+C_{nn}-C_{rr}-1>0', ref: ['Peres, PRL 77 (1996) 1413', 'Horodecki et al., PLA 223 (1996) 1'], r: '1.48 ± 0.10', s: '≫ 5σ' },
  { name: 'Steerable', what: 'one side steers the other’s state', short: 'one side steers the other', f: '\\lVert C\\rVert=\\sqrt{\\textstyle\\sum_{ij}C_{ij}^2}>1', ref: ['Costa, Angelo, PRA 93 (2016) 020103'], r: '1.47 ± 0.06', s: '8.3σ' },
  { name: 'Bell-nonlocal', what: 'no local hidden-variable model', short: 'no local hidden variables', f: '2\\sqrt{m_1+m_2}>2', ref: ['CHSH, PRL 23 (1969) 880', 'Horodecki et al., PLA 200 (1995) 340'], r: 'best axes', s: '5.2σ', s2: '5.1σ', r2: 'fixed axes' },
]
</script>

<template>
  <div class="hier">
    <div v-for="(l, i) in levels" :key="l.name" class="lvl" :class="['l' + i, { off: i + 1 > step, plain: !results }]">
      <div class="txt"><b>{{ l.name }}</b><span>{{ results ? l.short : l.what }}</span><small v-if="!results"><i v-for="r in l.ref" :key="r">{{ r }}</i></small></div>
      <div class="crit"><LaTeX :formula="l.f" /></div>
      <div v-if="results && l.s2" class="res"><b>{{ l.s2 }}</b><span>{{ l.r2 }}</span></div>
      <div v-if="results" class="res"><b>{{ l.s }}</b><span>{{ l.r }}</span></div>
    </div>
    <p class="cap">Each class contains the next: Bell-nonlocal ⊂ steerable ⊂ entangled.</p>
  </div>
</template>

<style scoped>
.hier { display:flex; flex-direction:column; gap:9px; }
.lvl { display:grid; grid-template-columns:minmax(0, 1fr) auto auto auto; align-items:center; gap:16px; padding:13px 18px; border:1.4px solid var(--model-accent); border-radius:9px; background:color-mix(in srgb, var(--model-accent) calc(4% + var(--k) * 5%), transparent); transition:opacity .45s; }
.lvl.off { opacity:.1; }
.l0 { --k:0; } .l1 { --k:1; margin-left:30px; } .l2 { --k:2; margin-left:60px; }
.lvl:not(.plain) { gap:12px; padding:13px 16px; } .lvl:not(.plain).l1 { margin-left:18px; } .lvl:not(.plain).l2 { margin-left:36px; }
.lvl:not(.plain) .txt span { white-space:nowrap; font-size:12.5px; } .lvl:not(.plain) .crit { font-size:13.5px; }
.txt b { display:block; white-space:nowrap; font-size:19px; font-weight:700; color:var(--model-accent); }
.txt span { display:block; margin-top:2px; font-size:13.5px; line-height:1.25; color:var(--model-muted); }
.crit { font-size:14.5px; color:var(--model-fg); white-space:nowrap; text-align:right; }
.txt small { display:block; margin-top:7px; } .txt small i { display:block; white-space:nowrap; font-size:10.5px; line-height:1.45; font-style:italic; color:var(--model-muted); }
.plain .txt span { white-space:nowrap; font-size:14px; }
.plain .crit { font-size:16.5px; }
.plain.lvl { padding:14px 20px 13px 18px; grid-template-columns:minmax(0, 1fr) auto; }
.res { text-align:right; min-width:92px; }
.res + .res { min-width:0; }
.l2 .res { min-width:0; }
.lvl:not(.l2) .res { grid-column:3 / span 2; }
.res b { display:block; font-size:25px; line-height:1; font-weight:700; letter-spacing:-.035em; color:var(--task-cls); }
.res span { display:block; margin-top:3px; font-size:12px; color:var(--model-muted); font-variant-numeric:tabular-nums; }
.cap { margin:2px 0 0; font-size:12.5px; font-style:italic; color:var(--model-muted); }
</style>
