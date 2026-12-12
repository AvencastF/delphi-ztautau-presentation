<script setup>
// The fit as forward folding: trial state -> reweight simulated decays -> predicted bins -> compare with data. Source: Ztautau_20261208.pptx, fit slides.
defineProps({ step: { type: Number, default: 99 } })
</script>

<template>
  <div class="ff">
    <div class="flow">
      <div class="bx s1"><h5><i>1</i>Spin coefficients</h5><div class="fq"><LaTeX formula="\mathbf c=\mathbf c_{\rm ref}+\delta\mathbf c" /></div><p>15 free parameters</p><p>reference: the generator</p></div>
      <div class="ar">→</div>
      <div class="bx s2" :class="{ off: step < 1 }"><h5><i>2</i>Event reweighting</h5><div class="fq"><LaTeX formula="r_e=1+\dfrac{\mathbf X_e\cdot\delta\mathbf c}{f_e}" /></div><p>generator-level spin analysers</p><p>of both <LaTeX formula="\tau" /> in each event</p></div>
      <div class="ar" :class="{ off: step < 2 }">→</div>
      <div class="bx s3" :class="{ off: step < 2 }"><h5><i>3</i>Templates</h5><div class="num"><b>2163</b><span>signal bins</span><b>441</b><span>control bins</span></div><p>15 angular distributions, 10 bins each</p><p>normalised per region: shape only</p></div>
      <div class="ar" :class="{ off: step < 3 }">→</div>
      <div class="bx s4" :class="{ off: step < 3 }"><h5><i>4</i>Least squares</h5><div class="fq"><LaTeX formula="\chi^2=\Delta^{\sf T}V^{-1}\Delta,\ \ \Delta=\mathbf n-\mathbf N" /></div><p>data minus prediction</p><p>event-level covariance</p></div>
    </div>
    <div class="back" :class="{ off: step < 3 }"><span>minimise with respect to <LaTeX formula="\delta\mathbf c" />, the scale factors and the nuisance parameters</span></div>
  </div>
</template>

<style scoped>
.flow { display:grid; grid-template-columns:minmax(0, .82fr) 18px minmax(0, 1.08fr) 18px minmax(0, 1.08fr) 18px minmax(0, 1.14fr); align-items:stretch; column-gap:4px; }
.bx { position:relative; padding:12px 12px 12px; border-radius:9px; background:var(--model-panel); border-top:3px solid var(--ink); transition:opacity .45s; }
.s2 { border-top-color:var(--task-seg); } .s3 { border-top-color:var(--task-cls); } .s4 { border-top-color:var(--model-accent); }
.off { opacity:.08; }
h5 i { margin-right:7px; font-style:normal; font-size:12px; color:var(--model-muted); }
h5 { margin:0 0 10px; font-size:15px; font-weight:700; color:var(--ink); white-space:nowrap; }
.fq { height:62px; display:flex; align-items:center; justify-content:center; font-size:14.5px; color:var(--ink); }
.num { height:62px; display:grid; grid-template-columns:auto 1fr; align-items:baseline; column-gap:8px; align-content:center; }
.num b { font-size:23px; line-height:1.1; font-weight:700; color:var(--task-cls); text-align:right; } .num > span { font-size:12.5px; color:var(--model-fg); }
p { margin:0; font-size:12.2px; line-height:1.5; color:var(--model-muted); white-space:nowrap; }
.ar { align-self:center; font-size:20px; color:var(--model-muted); text-align:center; transition:opacity .45s; }
.back { margin:8px 0 0 16%; height:28px; border:1.5px dashed var(--model-muted); border-top:0; border-radius:0 0 10px 10px; width:72%; position:relative; transition:opacity .45s; }
.back > span { position:absolute; left:50%; bottom:-10px; transform:translateX(-50%); padding:0 10px; background:var(--model-bg, #faf8f4); font-size:12.5px; font-style:italic; color:var(--model-muted); white-space:nowrap; }
</style>
