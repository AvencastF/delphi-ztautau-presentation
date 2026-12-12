---
layout: model
clicks: 3
---

# Entanglement, steering, Bell nonlocality

::stage::

<div class="cols" style="--cols: 1.3fr 1fr; gap: 30px">
<StateHierarchy :step="$clicks" />
<div>

- **Three properties, in increasing strength**
  - these are the three I report today
  - the matrix also gives concurrence and magic (backup)
- **The Bell test uses the CHSH combination**
  - four spin correlations along chosen axes
  - local hidden variables: at most 2
  - quantum mechanics: at most <LaTeX formula="2\sqrt2" />
  - <LaTeX formula="m_1, m_2" />: largest eigenvalues of <LaTeX formula="C^{\mathsf T}C" />, i.e. the best axes
- **Standard Model expectation**
  - <LaTeX formula="\tau" /> pairs from <LaTeX formula="Z" /> decay have all three properties
  - most clearly at 90° to the beam

</div>
</div>

<!--
Suppose we had this matrix, measured. What could we say about the state? Quantum information gives a hierarchy of properties for a two-qubit state. I will use three. They are not the only ones: the same matrix also gives the concurrence, the magic and others, and those numbers are in the backup. These three are the ones I report today.

[click] The weakest is entanglement. A state is entangled if it cannot be written as a mixture of product states. For our kind of state there is a simple witness: this combination of the diagonal elements, minus one. For any separable state it is zero or negative. If it is positive, the state is entangled.

[click] The middle one is steering. This is Schrödinger's word. It means that by choosing what to measure on one particle, one can steer the state of the other in a way that no local description of the second particle alone can reproduce. A sufficient criterion, due to Costa and Angelo, is that the norm of the correlation matrix exceeds one.

[click] The strongest is Bell nonlocality. One takes the CHSH combination of four correlations. For any local hidden-variable model it is at most two. Quantum mechanics allows up to two times the square root of two. For a given state, the largest value one can reach by choosing the axes is given by this formula, with the two largest eigenvalues of C transpose C. If it exceeds two, the state is Bell-nonlocal.

The three classes are nested. Every Bell-nonlocal state is steerable, every steerable state is entangled, and not the other way round.

What does the Standard Model predict here? Take the state of the previous slide and evaluate the three quantities on it. It passes all three bounds: the predicted tau pair is entangled, steerable and Bell-nonlocal. The margin is largest at ninety degrees to the beam and shrinks towards the beam direction, so the predicted numbers depend on the angular range one selects. I will give them for our selection together with the results.

Note the logic. We do not run a Bell experiment with detectors set at chosen angles. We measure the state, and we evaluate these quantities on the measured state. I will come back to what this implies at the end.

A spin correlation alone is not entanglement: a classical mixture is also correlated. These criteria are what separates the two. One more point before the experiment: how does this compare with a Bell test in an optics laboratory?
-->

<style>
.cols ul > li { font-size:18.5px; margin-bottom:12px; white-space:nowrap; }
.cols ul ul { margin-top:3px; }
.cols ul ul > li { font-size:15.4px; line-height:1.58; margin-bottom:0; white-space:nowrap; }
</style>
