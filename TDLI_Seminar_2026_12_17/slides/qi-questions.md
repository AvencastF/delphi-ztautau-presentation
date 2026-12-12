---
layout: model
clicks: 3
---

# From a matrix to quantum statements

::subtitle::

Three nested properties of a two-qubit state, each with a criterion on the measured <LaTeX formula="C" />

::stage::

<div class="cols" style="--cols: 1.3fr 1fr; gap: 30px">
<StateHierarchy :step="$clicks" />
<div>

- **All three are computed from the same 15 numbers**
- **Each has a bound** that no state outside the class can pass
  - the claim is the distance from the bound
- **<LaTeX formula="m_1, m_2" />**: the two largest eigenvalues of <LaTeX formula="C^{\mathsf T}C" />
  - the CHSH value for the best choice of axes
- **The Standard Model state**: inside all three classes
  - witness 1.53, <LaTeX formula="\lVert C\rVert" /> 1.48, CHSH 2.52

<p class="note">Criteria: Peres–Horodecki (entanglement), Costa–Angelo (steering), Horodecki (CHSH).</p>

</div>
</div>

<!--
Suppose we had this matrix, measured. What could we say about the state? Quantum information gives a hierarchy of properties for a two-qubit state. I will use three.

[click] The weakest is entanglement. A state is entangled if it cannot be written as a mixture of product states. For our kind of state there is a simple witness: this combination of the diagonal elements, minus one. For any separable state it is zero or negative. If it is positive, the state is entangled.

[click] The middle one is steering. This is Schrödinger's word. It means that by choosing what to measure on one particle, one can steer the state of the other in a way that no local description of the second particle alone can reproduce. A sufficient criterion is that the norm of the correlation matrix exceeds one.

[click] The strongest is Bell nonlocality. One takes the CHSH combination of four correlations. For any local hidden-variable model it is at most two. Quantum mechanics allows up to two times the square root of two. For a given state, the largest value one can reach by choosing the axes is given by this formula, with the two largest eigenvalues of C transpose C. If it exceeds two, the state is Bell-nonlocal.

The three classes are nested. Every Bell-nonlocal state is steerable, every steerable state is entangled, and not the other way round.

For the Standard Model matrix of the previous slide the three numbers are 1.53, 1.48 and 2.52: the predicted state is inside all three classes.

Note the logic. We do not run a Bell experiment with detectors set at chosen angles. We measure the state, and we evaluate these quantities on the measured state. I will come back to what this implies at the end.

So much for what we want. Now, how does one measure a spin correlation at all?
-->
