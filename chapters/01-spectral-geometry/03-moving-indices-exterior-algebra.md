# Chapter 1.3: Moving Indices with Exterior Algebra

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `prices.tex` (§2.2 & §2.3)  
> **Prerequisites:** [Chapter 1.2](02-strassen-comparison-and-geodesics.md), [Appendix C](../../appendices/C-probability-and-gaussians.md), [Appendix E.1](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 1.4: Crossing Wires Force Euclidean Geometry](04-crossing-wires-and-cat0.md)

---

## Learning Goals
- Use the exterior-algebra anticommutation identity $D_j L_i + L_i D_j = \delta_{ij} I$ to prove **single-index log-convexity** along a geodesic.
- Upgrade single-index convexity to **joint convexity** for moving multiple indices simultaneously under *any* coupling $\mu$.
- Deduce that every spectral space embeds into a **complete, uniquely geodesic, Busemann-convex** spectral space.

---

## 1. The Exterior-Algebra Trick (One Index)
- *[PSEUDO-TEXT]* Suppose $C$ lies at fraction $u$ along a geodesic from $A$ to $B$. How does $H(T_C)$ compare to $(1-u)H(T_A) + u H(T_B)$?
- Introduce creation $L_i$ and contraction $D_j$ on $\bigwedge^b k^Q$ ($Q = q^n$) with $D_j L_i + L_i D_j = \delta_{ij} I$ (works over $\mathbb{Z}$, hence every characteristic!).
- **The two-path wire diagram:**
  - Term 1 ($D_j L_i$): route $R$-wire $A \to C$, apply $L_i$ at $C$, route $R_+$-wire $C \to B$, contract with $T_B^n$ at $B$.
  - Term 2 ($L_i D_j$): contract with $T_A^n$ at $A$, route $R_-$-wire $A \to C$, apply $L_i$ at $C$, route $R$-wire $C \to B$.
  - Sum = $T_C^n \otimes E_{AB}(R)$!
- Tune the exterior degree $b$ so $R_\pm / R = Q^{\pm s + o(1)}$ to balance the two terms $\implies$ **Lemma (One Index):** $F(T_C) \le F(T_A)^{1-u} F(T_B)^u$.
- **[PLANNED FIGURE `fig_1_3_exterior_two_paths.png`]:** Diagram of the two wire implementations ($R, R_+$ vs. $R_-, R$) across sites $A - C - B$.

## 2. Moving Several Indices Together (Joint Convexity)
- *[PSEUDO-TEXT]* **Motivating example:** Move *both* ends of a binary wire from $a$ to $b$ together. Independent endpoint choices give $2t(1-t)d(a,b) > 0$, whereas synchronized choices give the sharp bound $0$!
- **Proposition (Joint Convexity of Placement):** For *any* joint law $\mu$ with the prescribed marginals $t_i$, $H(T; z) \le \mathbb{E}_\mu H(T; x)$.
- *Proof intuition (the binary-splitting table game):*
  - Recursively split $T^{\otimes n}$ using $D_j L_i + L_i D_j = \delta_{ij} I$, choosing the threshold $c$ at the midpoint of the range of coordinate differences $N_0 - N_1$.
  - Each split halves the variation of coordinate differences!
  - At the leaves, the upper-bound table is within $r\epsilon$ of an **additive** function $c_0 + \sum_i f_i(x_i)$, whose expectation is identical under *all* couplings with the same marginals!

## 3. Geodesic Extension & Busemann Convexity
- *[PSEUDO-TEXT]* Apply Joint Convexity to a single binary wire moving both ends synchronously $\implies$ **Busemann convexity**:
  $$d([a,b]_t, [c,e]_t) \le (1-t)d(a,c) + t d(b,e).$$
- Consequences: uniqueness of midpoints, iterated midpoint insertion + completion embeds any spectral space into a **complete uniquely geodesic spectral space** where every tensor price is convex along simultaneous geodesics!

## 4. Exercises (Planned)
1. Check $D_j L_i + L_i D_j = \delta_{ij} I$ by hand on $\bigwedge^1 k^3$ ($Q=3, b=1$).
2. Why does the ratio $R_+/R = (Q-b)/(b+1)$ hit $Q^{s+o(1)}$ when $b = \lfloor Q^{1-s} \rfloor$?
3. Show that Busemann convexity immediately implies uniqueness of $[a,b]_t$.
