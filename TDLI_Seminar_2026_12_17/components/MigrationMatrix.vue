<script setup>
// Fitted label-calibration factors: how often a true decay gets each label, data relative to simulation. Source: Ztautau_20261208.pptx, "Fit: ML calibration".
const labels = ['e', '\\mu', '\\pi', '\\rho']
const rows = [
  ['e', [['0.95', '0.04'], null, ['1.01', '0.50'], null]],
  ['\\mu', [null, ['0.97', '0.04'], ['0.59', '0.19'], null]],
  ['\\pi', [null, null, ['1.03', '0.06'], null]],
  ['\\rho', [null, null, ['1.13', '0.19'], ['0.90', '0.04']]],
]
</script>

<template>
  <div class="mm">
    <div class="top">label given by the classifier</div>
    <div class="tb">
      <i></i><i v-for="l in labels" :key="l" class="h"><LaTeX :formula="l" /></i>
      <template v-for="(r, i) in rows" :key="r[0]">
        <i class="h l"><LaTeX :formula="r[0]" /></i>
        <div v-for="(c, j) in r[1]" :key="j" class="cell" :class="{ d: i === j, f: c, x: !c }"><template v-if="c"><b>{{ c[0] }}</b><small>± {{ c[1] }}</small></template><small v-else>1</small></div>
      </template>
    </div>
    <div class="side">true decay</div>
    <p class="cap"><u class="k1"></u> measured in the fit <u class="k2"></u> fixed, or constrained</p>
  </div>
</template>

<style scoped>
.mm { position:relative; padding-left:26px; }
.top { margin:0 0 4px 44px; font-size:12px; text-align:center; color:var(--model-muted); }
.side { position:absolute; left:-30px; top:50%; transform:rotate(-90deg); font-size:12px; color:var(--model-muted); white-space:nowrap; }
.tb { display:grid; grid-template-columns:40px repeat(4, minmax(0, 1fr)); gap:4px; align-items:stretch; }
.h { font-style:normal; font-size:17px; text-align:center; align-self:center; color:var(--ink); }
.cell { height:42px; display:flex; flex-direction:column; align-items:center; justify-content:center; border-radius:6px; background:color-mix(in srgb, var(--model-muted) 9%, transparent); }
.cell.f { background:color-mix(in srgb, var(--task-cls) 16%, transparent); } .cell.d { background:color-mix(in srgb, var(--task-cls) 34%, transparent); }
.cell b { font-size:17px; line-height:1.1; color:var(--ink); } .cell small { font-size:11px; color:var(--model-muted); } .cell.x small { font-size:13px; }
.cap { margin:8px 0 0 44px; font-size:12px; color:var(--model-muted); white-space:nowrap; }
.cap u { display:inline-block; width:11px; height:11px; margin:0 5px 0 0; border-radius:2px; vertical-align:-1px; text-decoration:none; } .cap .k2 { margin-left:14px; }
.k1 { background:color-mix(in srgb, var(--task-cls) 34%, transparent); } .k2 { background:color-mix(in srgb, var(--model-muted) 16%, transparent); }
</style>
