<script setup>
// One row per quantity on a common axis: the bound with its excluded side shaded, the reference as a
// tick, the measurement as a point with its total uncertainty. Numbers are given by the slide.
// rows: { f (LaTeX) | name, v, e, txt, sig, cap, tone ('new' | 'old' | 'plain'), on (click step) }
const props = defineProps({
  rows: { type: Array, required: true }, lo: Number, hi: Number,
  bound: { type: Number, default: null }, boundLabel: { type: String, default: '' },
  refs: { type: Array, default: () => [] },
  step: { type: Number, default: 99 }, labelWidth: { type: String, default: '150px' },
  valueWidth: { type: String, default: '118px' }, sigWidth: { type: String, default: '0px' },
  ticks: { type: Array, default: () => [] },
})
const P = v => (v - props.lo) / (props.hi - props.lo) * 100 + '%'
const Wd = w => w / (props.hi - props.lo) * 100 + '%'
</script>

<template>
  <div class="tracks" :style="{ '--lw': labelWidth, '--vw': valueWidth, '--sw': sigWidth }">
    <div v-for="(r, i) in rows" :key="i" class="row" :class="[r.tone || 'new', { off: (r.on || 0) > step }]">
      <span class="n"><LaTeX v-if="r.f" :formula="r.f" /><template v-else>{{ r.name }}</template><small v-if="r.sub">{{ r.sub }}</small></span>
      <span class="track">
        <i v-if="bound !== null" class="excl" :style="{ width: P(bound) }"></i>
        <i v-if="bound !== null" class="bound" :style="{ left: P(bound) }"></i>
        <i v-if="refs[i] !== undefined && refs[i] !== null" class="sm" :style="{ left: P(refs[i]) }"></i>
        <i class="bar" :style="{ left: P(r.v - r.e), width: Wd(2 * r.e) }"></i>
        <i class="mark" :style="{ left: P(r.v) }"></i>
      </span>
      <span class="v">{{ r.txt }}</span>
      <span v-if="sigWidth !== '0px'" class="s"><b>{{ r.sig }}</b><em v-if="r.cap">{{ r.cap }}</em></span>
    </div>
    <div class="axis">
      <span></span>
      <span class="track"><i v-for="t in ticks" :key="t" class="tick" :style="{ left: P(t) }">{{ t }}</i><i v-if="bound !== null && boundLabel" class="blab" :style="{ left: P(bound) }">{{ boundLabel }}</i></span>
    </div>
  </div>
</template>

<style scoped>
.tracks { --c: var(--task-cls); }
.row, .axis { display:grid; grid-template-columns:var(--lw) minmax(0, 1fr) var(--vw) var(--sw); gap:12px; align-items:center; }
.row { height:38px; border-top:1px solid var(--model-line); transition:opacity .45s; }
.row.off { opacity:.1; }
.n { font-size:16px; font-weight:600; color:var(--model-fg); white-space:nowrap; line-height:1.1; }
.n small { display:block; margin-top:2px; font-size:11.5px; font-weight:400; color:var(--model-muted); }
.v { text-align:right; font-size:15.5px; font-weight:700; font-variant-numeric:tabular-nums; white-space:nowrap; color:var(--c); }
.s { text-align:right; line-height:1.05; }
.s b { display:block; font-size:21px; font-weight:700; letter-spacing:-.03em; color:var(--c); white-space:nowrap; }
.s em { display:block; font-size:10.5px; font-style:normal; color:var(--model-muted); white-space:nowrap; }
.track { position:relative; display:block; height:100%; }
.track i { position:absolute; display:block; font-style:normal; }
.excl { left:0; top:0; bottom:0; background:var(--model-accent); opacity:.09; }
.bound { top:0; bottom:0; width:2px; margin-left:-1px; background:var(--model-accent); }
.sm { top:5px; bottom:5px; width:4px; margin-left:-2px; background:var(--model-muted); opacity:.32; }
.bar { top:50%; height:4px; margin-top:-2px; border-radius:2px; background:var(--c); }
.mark { top:50%; width:12px; height:12px; margin:-6px 0 0 -6px; border-radius:50%; background:var(--c); }
.old { --c: var(--model-muted); }
.old .n { font-weight:400; font-size:14px; color:var(--model-muted); } .old .v { font-weight:500; font-size:14px; }
.old .bar { height:2px; margin-top:-1px; } .old .mark { width:8px; height:8px; margin:-4px 0 0 -4px; }
.plain { --c: var(--model-fg); }
.axis { height:22px; border-top:1px solid var(--model-muted); }
.tick { top:3px; transform:translateX(-50%); font-size:11.5px; color:var(--model-muted); font-variant-numeric:tabular-nums; }
.blab { top:3px; transform:translateX(-50%); font-size:11.5px; font-weight:700; color:var(--model-accent); white-space:nowrap; background:var(--model-bg); padding:0 3px; }
</style>
