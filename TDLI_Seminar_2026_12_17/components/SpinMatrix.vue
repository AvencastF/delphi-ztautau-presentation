<script setup>
// The 3 x 3 correlation matrix C and the two polarisation vectors, as a table of numbers.
// c: rows n, r, k (tau+) by columns n, r, k (tau-); e: uncertainties (optional); b: [B+, B-] each (n, r, k).
const props = defineProps({ c: Array, e: { type: Array, default: null }, b: { type: Array, default: null }, be: { type: Array, default: null }, title: String, tone: { type: String, default: 'ref' }, big: { type: Boolean, default: false } })
const ax = ['n', 'r', 'k']
const shade = v => `color-mix(in srgb, ${v >= 0 ? 'var(--task-cls)' : 'var(--model-accent)'} ${Math.min(Math.abs(v), 1) * 62}%, transparent)`
const f = (v, d = 2) => (v < 0 ? '−' : v > 0 ? '+' : '') + Math.abs(v).toFixed(d)
</script>

<template>
  <div class="sm" :class="[tone, { big }]">
    <h4>{{ title }}</h4>
    <div class="grid">
      <span></span><span v-for="a in ax" :key="a" class="h"><LaTeX :formula="`\\tau^-\\!,\\,${a}`" /></span>
      <template v-for="(row, i) in c" :key="i">
        <span class="h l"><LaTeX :formula="`\\tau^+\\!,\\,${ax[i]}`" /></span>
        <span v-for="(v, j) in row" :key="j" class="cell" :class="{ big: Math.abs(v) > .4 }" :style="{ background: shade(v) }">
          <b>{{ f(v) }}</b><small v-if="e">± {{ e[i][j].toFixed(2) }}</small>
        </span>
      </template>
    </div>
    <div v-if="b" class="pol">
      <span v-for="(v, i) in b" :key="i"><LaTeX :formula="i ? '\\mathbf{B}^-' : '\\mathbf{B}^+'" /> = ({{ v.map(x => f(x)).join(', ') }})<small v-if="be"> ± {{ be }}</small></span>
    </div>
  </div>
</template>

<style scoped>
h4 { margin:0 0 7px; font-size:13px; font-weight:650; letter-spacing:.07em; text-transform:uppercase; color:var(--model-muted); }
.grid { display:grid; grid-template-columns:58px repeat(3, 1fr); gap:4px; }
.h { display:flex; align-items:center; justify-content:center; font-size:12.5px; color:var(--model-muted); height:22px; }
.h.l { height:auto; justify-content:flex-start; }
.cell { display:flex; flex-direction:column; align-items:center; justify-content:center; height:58px; border-radius:5px; font-variant-numeric:tabular-nums; color:var(--model-fg); outline:1px solid var(--model-line); outline-offset:-1px; }
.cell b { font-size:19px; font-weight:600; line-height:1.05; }
.cell.big b { font-size:22px; font-weight:700; }
.cell small { font-size:11.5px; color:var(--model-muted); }
.cell.big small { color:var(--model-fg); opacity:.72; }
.pol { display:flex; gap:18px; margin-top:8px; font-size:13px; color:var(--model-muted); font-variant-numeric:tabular-nums; }
.pol small { font-size:12px; }
.big .grid { grid-template-columns:64px repeat(3, 1fr); gap:6px; }
.big .cell { height:86px; border-radius:7px; }
.big .cell b { font-size:25px; } .big .cell.big b { font-size:31px; }
.big .h { font-size:14.5px; height:26px; }
.big .pol { font-size:15px; margin-top:12px; }
</style>
