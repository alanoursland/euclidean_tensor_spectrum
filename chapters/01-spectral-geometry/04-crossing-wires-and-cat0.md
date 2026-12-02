# Chapter 1.4: Crossing Wires Force Euclidean Geometry

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `curvature.tex` (and `crossing-appendix.tex`)  
> **Prerequisites:** [Chapter 1.3](03-moving-indices-exterior-algebra.md), [Appendix A](../../appendices/A-linear-algebra-refresher.md), [Appendix E.3](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 2.1: Copying a Common Label & Submodularity](../02-mean-width-hilbert/01-copying-labels-and-submodularity.md)

---

## Learning Goals
- Understand the **Shifted Crossing Identity**: decomposing two crossing wires into two tensors factoring across opposite cuts with tradeoff exponents $\sqrt{t^2+u^2 \pm \delta}$.
- Prove **Norm Rigidity**: any normed plane realized by spectral wire distances MUST obey the parallelogram law (inner product!).
- Upgrade Busemann convexity to **CAT(0) nonpositive curvature** (Hadamard spectral spaces) and prove the **Rectangle & Cube Filling** theorem.

---

## 1. The Shifted Crossing Identity
- *[PSEUDO-TEXT]* Given two crossing wires $E_{X_+ X_-}(d_X) E_{Y_+ Y_-}(d_Y)$ with $\log_2 d_X \approx nt$ and $\log_2 d_Y \approx nu$, Theorem 3.1 decomposes their product over $\mathbb{Z}$ as $T_+ + T_-$ whose flattening ranks across $X_+Y_+ \mid X_-Y_-$ and $X_+Y_- \mid X_-Y_+$ are at most $2^{n\sqrt{S+\delta}+o(n)}$ and $2^{n\sqrt{S-\delta}+o(n)}$ ($S = t^2 + u^2$, $-S < \delta < S$).
- Briefly explain the fermionic/energy-cutoff source of the identity (referencing `crossing-appendix.tex`).
- **[PLANNED FIGURE `fig_1_4_crossing_cuts.png`]:** Recreation of Paper Figure 3 (the two factorizations $T_+$ and $T_-$ with internal wires $r_+$ and $r_-$).

## 2. Norm Rigidity: Why Non-Euclidean Norms Die
- *[PSEUDO-TEXT]* Place terminals at $\pm x, \pm y$ in a normed plane $V$. Let $f, g$ be the dual norm derivatives at smooth unit vectors $x, y$.
- **Proof of Lemma (Norm Rigidity):** If $\|tf+ug\|_*^2 + \|tf-ug\|_*^2 > 2(t^2+u^2)$, choose $\delta$ in $(S - A_-^2, A_+^2 - S)$ and push the two internal factorization centers apart to $\pm \varepsilon z_\pm$.
  - Moving centers apart shortens the outer wires by $\varepsilon A_\pm$, while the internal wire costs $\varepsilon \sqrt{S \pm \delta} < \varepsilon A_\pm$!
  - Strict savings on *both* $T_+$ and $T_-$ contradict subadditivity!
- Extending to all dual vectors $\implies$ parallelogram law on $V^*$ $\implies$ $V$ is Euclidean!
- **[PLANNED FIGURE `fig_1_4_norm_rigidity.png`]:** Visual comparison of the $\ell_1$ or $\ell_\infty$ unit ball vs. Euclidean circle showing how pushing centers $\pm \varepsilon z_\pm$ saves total wire cost.

## 3. From Norm Rigidity to CAT(0) Curvature
- *[PSEUDO-TEXT]* **Step 1 (Linearly separating geodesics span a Euclidean sector):** If $d(a(r), b(r)) = cr$, the geodesic interpolation map $H(u,v)$ pulls back a seminorm; by Norm Rigidity, it must be Euclidean!
- **Step 2 (Tangent cone at the midpoint):** Rescale a complete geodesic spectral space at midpoint $m = [x,y]_{1/2}$ by $j \to \infty$ and take a pointed ultralimit. The three geodesics from $m$ to $x,y,z$ become rays with linear separation $\implies$ Euclidean sectors $\implies$ **Squared Midpoint Inequality**:
  $$d(z,x)^2 + d(z,y)^2 \ge 2d(z,m)^2 + \tfrac{1}{2} d(x,y)^2.$$
- **Corollary:** Every complete geodesic spectral space is **CAT(0)** (a *Hadamard spectral space*), and obeys the four-point **quadrilateral inequality**:
  $$d(A,C)^2 + d(B,D)^2 \le d(A,B)^2 + d(B,C)^2 + d(C,D)^2 + d(D,A)^2.$$
- **[PLANNED FIGURE `fig_1_4_cat0_midpoint.png`]:** Comparison triangle showing the CAT(0) "thinner than Euclidean" squared midpoint bound.

## 4. Filling Rectangles and Cubes
- *[PSEUDO-TEXT]* Show that 4 points with Euclidean rectangle distances span an isometric Euclidean rectangle inside any CAT(0) space; inductively, corners of a Euclidean $d$-cube span an isometric convex $d$-cube! (Direct bridge to Unit 3's Cube Exclusion!)

## 5. Exercises (Planned)
1. Test the 4-corner Hamming square from Chapter 0.2 against the quadrilateral inequality—watch it fail!
2. Verify that at $\delta = 0$, $t = u = 1$, the crossing rank exponent is $\sqrt{2} \approx 1.414$ (strictly less than $2$, the trivial cut rank!).
