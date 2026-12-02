# Chapter 2.3: From Finite Flats to Hilbert Space

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `hilbert.tex`  
> **Prerequisites:** [Chapter 2.2](02-the-mean-width-law.md), [Appendix A](../../appendices/A-linear-algebra-refresher.md), [Appendix C](../../appendices/C-probability-and-gaussians.md)  
> **Next:** [Chapter 3.1: Field Transfer & Cube Exclusion](../03-cube-exclusion-routing/01-field-transfer-and-cube-exclusion.md)

---

## Learning Goals
- See why a single finite flat $\mathbb{R}^D$ might *not* assign equal prices to congruent placements of a general tensor $T$.
- Use **Gaussian random embeddings** + the **Gaussian Poincaré inequality** + **polar decomposition** to force any finite family of congruent placements to have nearly equal prices in $\mathbb{R}^N$ ($N \gg 1$).
- Pass to a single **isometry-invariant, homogeneous, jointly convex** price system on *any* real Hilbert space $K$ via Tychonoff compactness.
- Derive two immediate payoffs: operator-norm contraction $H(T; Lx) \le \|L\| H(T; x)$, and **sharpness** of the crossing exponent $\sqrt{t^2+u^2}$!

---

## 1. The Symmetry Gap & Gaussian Concentration
- *[PSEUDO-TEXT]* The Mean-Width Law fixes *diagonals* on $\mathbb{R}^D$, but what about a general tensor $T$ rotated by an orthogonal matrix $Q$?
- Embed an $m$-dimensional subspace $E \subset K$ into a huge spectral flat $\mathbb{R}^N$ via $A = G/\sqrt{N}$ ($G$ standard Gaussian $N \times m$ matrix).
  - By rotational invariance of $G$, $f_x(G) = H_N(T; Ax)$ and $f_y(G) = H_N(T; Ay)$ have **identical expectations** whenever $x$ and $y$ are congruent!
  - By the Lipschitz transport bound, $f_x$ has Frobenius Lipschitz constant $L = O(N^{-1/2})$.
  - By the **Gaussian Poincaré inequality** (Appendix C), $\operatorname{Var}(f_x(G)) \le \frac{\pi^2}{8} L^2 = O(N^{-1}) \to 0$!
  - By polar decomposition $J = A(A^*A)^{-1/2}$, $J$ is an exact linear isometry with $\|J - A\| \to 0$ in probability.

## 2. Building One System on All of Hilbert Space $K$
- *[PSEUDO-TEXT]* Index choices by finite triples $(E, \mathcal{C}, q)$ (subspace, finite list of congruence comparisons, tolerance $1/q$), extend $J$ by orthogonal projection onto $E$, and take a convergent subnet in the compact product space $\prod [0, \sum b_i \|x_i\|]$.
- Verify all axioms in the limit: compatibility, mean-width normalization $W(S)$, joint convexity, homogeneity, and isometry invariance!
- **Operator contraction bound:** Use SVD to express any contraction $L$ ($|s_i| \le 1$) as a convex combination of orthogonal maps $\implies H(T; Lx) \le \|L\| H(T; x)$.

## 3. Payoff: Sharpness of the Crossing Exponent $\sqrt{t^2+u^2}$
- *[PSEUDO-TEXT]* Prove Corollary (`cor:crossing-sharp`): placing $X_\pm$ at $\pm e_1$ and $Y_\pm$ at $\pm e_2$ in a spectral Euclidean plane proves that the crossing rank exponent $\sqrt{t^2+u^2}$ from Chapter 1.4 is **exact** (even in the Zariski closure!) over every field!
- **[PLANNED FIGURE `fig_2_3_crossing_sharpness.png`]:** Orthonormal placement $\pm e_1, \pm e_2$ in $\mathbb{R}^2$ with optimal center directions $z_\pm = (te_1 \pm ue_2)/\sqrt{t^2+u^2}$.

## 4. Exercises (Planned)
1. Why is the $1/\sqrt{N}$ scaling in $A = G/\sqrt{N}$ what makes the variance vanish as $N \to \infty$?
2. Verify that any diagonal matrix with entries in $[-1,1]$ is a convex combination of diagonal $\pm 1$ matrices.
