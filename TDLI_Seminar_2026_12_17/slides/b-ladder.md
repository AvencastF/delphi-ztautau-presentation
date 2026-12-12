---
layout: model
---

# The precision ladder, all rows

::subtitle::

Same 2.66 million simulated events in every row · expected fits, statistical uncertainty only

::stage::

| Tau frame | Rho analyser | Samples | <LaTeX formula="\sigma(C_{TT})" /> | <LaTeX formula="\sigma(W)" /> | CHSH, Gaussian |
|---|---|---|---|---|---|
| visible axis | direction | 1 | 0.137 | 0.388 | – |
| visible axis | full <LaTeX formula="\pi,\pi^0" /> | 1 | 0.071 | 0.141 | 3.1σ |
| EveNet | full <LaTeX formula="\pi,\pi^0" /> | 1 | 0.056 | 0.108 | 4.2σ |
| EveNet | direction | 16 | 0.080 | 0.156 | 2.8σ |
| EveNet | full <LaTeX formula="\pi,\pi^0" /> | 16 | <span class="win">0.047</span> | <span class="win">0.092</span> | <span class="win">4.9σ</span> |

<p class="note">“Visible axis” is our own approximation of a classical reconstruction, not DELPHI’s code. Training from scratch instead of from the pretrained model was not propagated to the fit; in the machine-learning metrics the difference is about 10%.</p>
