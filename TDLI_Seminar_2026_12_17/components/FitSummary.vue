<script setup>
// Observed values with statistical and total uncertainty against the reference, per group on its own
// axis.  Numbers: data/summary.json (made by data/make_data.py; systematic = total minus statistical
// of the observed fit, in quadrature).
import { computed } from 'vue'
import numbers from '../data/summary.json'
const props = defineProps({ set: { type: String, default: 'quantities' }, columns: { type: Number, default: 2 } })
const tex = { purity: '\\mathrm{Tr}\\,\\rho^2', W: 'W-1', concurrence: '\\text{concurrence}', negativity: '\\text{negativity}',
  steering: '\\lVert C\\rVert', steering_two_settings: '\\text{two settings}', Bell_kr: '|C_{kk}-C_{rr}|', Bell_kn: '|C_{kk}+C_{nn}|',
  Bell_nr: '|C_{nn}-C_{rr}|', Bell_mean: '\\text{mean of first two}', chsh: '2\\sqrt{m_1+m_2}', C_TT: 'C_{TT}', C_TN: 'C_{TN}',
  magic: '\\text{magic}', 'S(A|B)': 'S(A|B)', S: 'S' }
const name = n => tex[n] || n.replace(/^B_A(.)$/, 'B^+_$1').replace(/^B_B(.)$/, 'B^-_$1').replace(/^C_(..)$/, 'C_{$1}')
const groups = computed(() => numbers[props.set].map(g => {
  const all = g.rows.flatMap(r => [r.value - r.total, r.value + r.total, r.reference, ...(r.boundary === null ? [] : [r.boundary])])
  const span = Math.max(...all) - Math.min(...all), lo = Math.min(...all) - 0.08 * span, hi = Math.max(...all) + 0.08 * span
  const P = v => (v - lo) / (hi - lo) * 100
  return { title: g.title, rows: g.rows.map(r => ({ ...r, f: name(r.name), at: P(r.value), ref: P(r.reference),
    stat: [P(r.value - r.stat), 2 * r.stat / (hi - lo) * 100], tot: [P(r.value - r.total), 2 * r.total / (hi - lo) * 100],
    bound: r.boundary === null ? null : P(r.boundary), below: r.beyond === 'below',
    txt: r.value.toFixed(3).replace('-', '−') + ' ± ' + r.stat.toFixed(3) + ' ± ' + r.syst.toFixed(3), sm: r.reference.toFixed(3).replace('-', '−') })) }
}))
</script>

<template>
  <div class="fs" :style="{ columnCount: columns }">
    <section v-for="g in groups" :key="g.title">
      <h4>{{ g.title }}<span>observed ± stat ± syst</span><span>SM Ref.</span></h4>
      <div v-for="r in g.rows" :key="r.name" class="row">
        <span class="n"><LaTeX :formula="r.f" /><sup v-if="r.nonlinear">†</sup></span>
        <span class="track">
          <i v-if="r.bound !== null" class="excl" :style="r.below ? { left: r.bound + '%', right: 0 } : { left: 0, width: r.bound + '%' }"></i>
          <i v-if="r.bound !== null" class="bound" :style="{ left: r.bound + '%' }"></i>
          <i class="sm" :style="{ left: r.ref + '%' }"></i>
          <i class="tot" :style="{ left: r.tot[0] + '%', width: r.tot[1] + '%' }"></i>
          <i class="stat" :style="{ left: r.stat[0] + '%', width: r.stat[1] + '%' }"></i>
          <i class="mark" :style="{ left: r.at + '%' }"></i>
        </span>
        <span class="v">{{ r.txt }}</span>
        <span class="r">{{ r.sm }}</span>
      </div>
    </section>
  </div>
</template>

<style scoped>
.fs { column-gap:34px; }
section { break-inside:avoid; margin-bottom:11px; }
h4, .row { display:grid; grid-template-columns:104px minmax(0, 1fr) 148px 46px; gap:10px; align-items:center; }
h4 { margin:0 0 2px; padding-bottom:3px; border-bottom:1px solid color-mix(in srgb, var(--model-muted) 45%, transparent); font-size:11px; font-weight:700; letter-spacing:.07em; text-transform:uppercase; color:var(--model-accent); grid-template-columns:minmax(0, 1fr) 148px 46px; }
h4 span { font-size:9.5px; font-weight:500; letter-spacing:0; text-transform:none; color:var(--model-muted); text-align:right; }
.row { height:21.5px; }
.n { font-size:12.5px; color:var(--model-fg); white-space:nowrap; }
.n sup { font-size:8px; color:var(--model-muted); }
.track { position:relative; height:100%; }
.track i { position:absolute; top:50%; }
.excl { top:1px !important; bottom:1px; background:color-mix(in srgb, var(--model-accent) 11%, transparent); }
.bound { top:1px !important; bottom:1px; width:1.4px; margin-left:-.7px; background:var(--model-accent); }
.sm { height:13px; width:2px; margin:-6.5px 0 0 -1px; background:var(--model-muted); opacity:.75; }
.tot { height:1.6px; margin-top:-.8px; background:var(--task-cls); }
.stat { height:5px; margin-top:-2.5px; border-radius:2px; background:color-mix(in srgb, var(--task-cls) 45%, transparent); }
.mark { width:8px; height:8px; margin:-4px 0 0 -4px; border-radius:50%; background:var(--task-cls); }
.v, .r { font-size:11.5px; text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap; color:var(--model-fg); }
.r { color:var(--model-muted); }
</style>
