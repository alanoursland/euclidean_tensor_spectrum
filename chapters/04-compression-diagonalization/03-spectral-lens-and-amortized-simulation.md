# Chapter 4.3: The Spectral Lens & Amortized Simulation

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `descent.tex`  
> **Prerequisites:** [Chapter 4.2](02-exact-descent-with-tag-gates.md), [Chapter 3.5](../03-cube-exclusion-routing/05-almost-linear-tagged-permutations.md)  
> **Next:** [Chapter 4.4: The Diagonal Contradiction](04-the-diagonal-contradiction.md)

---

## Learning Goals
- Understand why simply iterating `prop:oracle-descent` + `thm:cheaptag` fails without catalyst reuse (new catalyst ports blow up boundary size $e$).
- Master the **Spectral Lens Lemma (`lem:lens`)** and **Grid Reuse (`lem:reuse`)**: splicing catalyst rails through $g$ consecutive cells on a $k$-dimensional grid $\{3,6,\dots,3g\}^k$ to far-away foci $\pm R e_j$ cuts open catalyst ports by $g$ while losing only $O_k(Eg^2/R)$ in excess wire length!
- Prove **Theorem `thm:collapse` (Amortized Simulation)**: for *any* fixed $A$, a batch of $q = V^{o(1)}$ copies of a size-$V$ tick (with $\le V/w^{A'}$ pins) can be approximated in size $\le qV / w^A$ with pointwise gap $V^{1-o(1)}$!

---

## 1. The Spectral Lens (`lem:lens`) & Grid Reuse (`lem:reuse`)
- *[PSEUDO-TEXT]* Place $g^k$ cells on $\{3,6,\dots,3g\}^k$ and $2k$ foci at $\pm R e_j$ ($R \ge 8g$).
- Run each external wire pair as a **rail** from $-R e_j$, through $g$ cells along a coordinate line, to $+R e_j$.
- **The geometry magic:** Every interior link + cell passage telescopes to its exact longitudinal length; only the two sloping end-links add excess length
  $$\sqrt{a^2 + \|u\|^2} - a \le \frac{\|u\|^2}{2a} = O_k(g^2/R)!$$
- Taking $R = V^{o(1)}$ large enough makes $Eg^2/R = o(D)$ while $Rg^k = o(D)$, preserving gap $V^{1-o(1)}$ while dividing open catalyst ports per copy by $g$!
- **[PLANNED FIGURE `fig_4_3_spectral_lens.png`]:** Matplotlib recreation of Paper Figure 5 (the 2D grid of cells, far-away foci $\pm R e_1, \pm R e_2$, sloping end-links with perpendicular offset $\|u\|$, and zoomed-in cell frame).

## 2. Iterating the Descent (`thm:collapse`)
- *[PSEUDO-TEXT]* Plug `thm:cheaptag` ($r = a/4$) into `prop:oracle-descent` ($b = a/2$):
  - Each round shrinks size per tick from $V / w^{bi}$ to $V / w^{b(i+1)}$.
  - Grid reuse with $g = \lceil w^{A'} \rceil$ resets open catalyst bits per tick back below $V/w^{A'}$.
  - After $L = \lceil A/b \rceil$ fixed rounds, size per tick is $\le V / w^A$ with $q \le V^{o(1)}$ and gap $V^{1-o(1)}$!
