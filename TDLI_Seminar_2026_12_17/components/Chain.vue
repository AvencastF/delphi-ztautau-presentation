<script setup>
// The analysis chain as a row of steps; `step` reveals them one by one.
defineProps({ steps: { type: Array, required: true }, step: { type: Number, default: 99 } })
</script>

<template>
  <div class="chain" :style="{ '--n': steps.length }">
    <div v-for="(s, i) in steps" :key="s.t" class="box" :class="[s.tone, { off: i > step }]">
      <i>{{ i + 1 }}</i>
      <b>{{ s.t }}</b>
      <span v-for="l in s.l" :key="l">{{ l }}</span>
    </div>
  </div>
</template>

<style scoped>
.chain { display:grid; grid-template-columns:repeat(var(--n), minmax(0, 1fr)); gap:16px; }
.box { position:relative; padding:14px 13px 13px; border-top:3px solid var(--c, var(--model-muted)); background:var(--model-panel); border-radius:0 0 7px 7px; min-height:236px; transition:opacity .45s; }
.box.off { opacity:.1; }
.box:not(:last-child)::after { content:''; position:absolute; right:-13px; top:34px; border:6px solid transparent; border-left-color:var(--model-muted); }
.box i { display:block; font-style:normal; font-size:12px; font-weight:700; letter-spacing:.08em; color:var(--c, var(--model-muted)); }
.box b { display:block; margin:3px 0 9px; font-size:18.5px; line-height:1.15; font-weight:700; color:var(--model-fg); }
.box span { display:block; position:relative; padding-left:11px; margin-top:7px; font-size:14.5px; line-height:1.3; color:var(--model-muted); }
.box span::before { content:''; position:absolute; left:0; top:.55em; width:4px; height:4px; border-radius:50%; background:var(--model-muted); }
.data { --c: var(--ink); } .ml { --c: var(--task-cls); } .fit { --c: var(--model-accent); } .sim { --c: var(--task-ssl); }
</style>
