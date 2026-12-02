# Chapter 2.3: From Finite Flats to Hilbert Space

> **Status:** `Draft`  
> **Source:** `hilbert.tex`  
> **Prerequisites:** [Chapter 2.2](02-the-mean-width-law.md), [Appendix A.6](../../appendices/A-linear-algebra-refresher.md), [Appendix C.3](../../appendices/C-probability-and-gaussians.md), [Appendix E.2](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 3.1: Field Transfer & Cube Exclusion](../03-cube-exclusion-routing/01-field-transfer-and-cube-exclusion.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- See why a single finite flat $\mathbb{R}^D$ does not automatically guarantee **isometry invariance** for general (non-diagonal) tensors.
- Follow the **Gaussian concentration + polar decomposition** argument proving **Theorem 2.4 (`thm:hilbert`)**: given spectral flats of all finite dimensions $N$, *any* real Hilbert space $K$ admits a single isometry-invariant, homogeneous, jointly convex spectral price system!
- Derive two immediate payoffs: the **operator contraction bound** $H(T; Lx) \le \|L\|\, H(T; x)$, and **sharpness of the crossing exponent $\sqrt{t^2 + u^2}$** (`cor:crossing-sharp`).

---

## 1. The Symmetry Gap & High-Dimensional Concentration

The Mean-Width Law (Chapter 2.2) completely pins down the price of every *diagonal* tensor $\Delta_S(q)$ on any spectral flat $\mathbb{R}^D$. For a **general** tensor $T$, however, rotating its placement $x \mapsto Qx$ inside a single flat $\mathbb{R}^D$ could a priori change $H_D(T; x)$!

How do we make $H(T; x)$ **perfectly isometry-invariant** (depending only on the pairwise distances $\|x_i - x_j\|$) on an *arbitrary* real Hilbert space $K$ (even infinite-dimensional or uncountable)?

**The High-Dimensional Concentration Idea:**  
Suppose we have a spectral flat $\mathbb{R}^N$ (homogenized by Lemma 2.1) for every finite $N \ge 1$—a hypothesis we will prove in Units 3–4! Given any finite-dimensional subspace $E \subset K$ ($m = \dim E$) and any finite list of congruent placement pairs $(T, x, y)$ in $E$ (meaning $y_i = Q x_i + v$ for an orthogonal map $Q$ on $E$), embed $E$ into a **huge** flat $\mathbb{R}^N$ via a random Gaussian matrix:
$$A = \frac{1}{\sqrt{N}} G, \qquad G \in \mathbb{R}^{N \times m} \text{ with i.i.d. } N(0, 1) \text{ entries}.$$

Watch three miracles happen simultaneously as $N \to \infty$:
1. **Equal expectations:** Because $H_N$ is translation-invariant ($Av$ drops out) and $GQ \stackrel{d}{=} G$ (rotational invariance of Gaussians!), $f_x(G) = H_N(T; Ax)$ and $f_y(G) = H_N(T; Ay)$ have the **exact same expectation**:
   $$\mathbb{E}\bigl[f_x(G)\bigr] = \mathbb{E}\bigl[f_y(G)\bigr]!$$
2. **Vanishing variance:** By the index-transport bound, $f_x(G)$ is $L$-Lipschitz in Frobenius norm with $L \le N^{-1/2} \sum_i b_i \|x_i\|$ ($b_i = \log_2 d_i$). By the **Gaussian Poincaré Inequality** ([Appendix C.3](../../appendices/C-probability-and-gaussians.md#c3-the-gaussian-poincaré-inequality-4-line-proof)):
   $$\operatorname{Var}\bigl(f_x(G)\bigr) \le \frac{\pi^2}{8} L^2 = O(N^{-1}) \xrightarrow{N \to \infty} 0!$$
   By Chebyshev's inequality, with probability $\to 1$, *every* $f_x(G)$ and $f_y(G)$ sits within $\varepsilon/4$ of their shared expectation!
3. **Near-isometry $\to$ Exact isometry:** Because $m = \dim E$ is fixed, $A^T A \to I_m$ in probability as $N \to \infty$. Its **polar factor** $J = A(A^T A)^{-1/2}$ ([Appendix A.6](../../appendices/A-linear-algebra-refresher.md#a6-svd-and-polar-decomposition-used-in-chapter-23)) is an **exact linear isometry** $E \to \mathbb{R}^N$ with $\|J - A\| \to 0$! Hence for large enough $N$, some concrete isometry $J: E \to \mathbb{R}^N$ satisfies
   $$\bigl|H_N(T; Jx) - H_N(T; Jy)\bigr| < \varepsilon$$
   simultaneously for every triple $(T, x, y)$ in our finite list!

---

## 2. One Price System on All of Hilbert Space $K$ (`thm:hilbert`)

> **Theorem 2.4 (Isometry-Invariant Spectral Prices — `thm:hilbert`):**  
> Let $k$ be a field over which there is a spectral flat in every finite dimension, and let $K$ be any real Hilbert space. Then there is a compatible spectral price system $H(T; x)$ on $K$ over $k$ whose binary wire distance is $\|u - v\|$, such that for every nonzero $T$:
> - $H(T; x)$ is **jointly convex** in $x = (x_1, \dots, x_r)$,
> - $H(T; x)$ is **isometry-invariant** (depends only on $\|x_i - x_j\|$), and
> - $H(T; tx) = t H(T; x)$ for all $t \ge 0$.

**Proof (Tychonoff Compactness):**
Index our finite-dimensional choices by triples $(E, \mathcal{C}, q)$—a finite-dimensional subspace $E \subset K$, a finite set $\mathcal{C}$ of congruence comparisons in $E$, and an integer $q \ge 1$ (tolerance $1/q$). For each triple, take the isometry $J: E \to \mathbb{R}^N$ from Section 1 and compose it with orthogonal projection $\Pi_E: K \to E$ to get a contraction $B = J \circ \Pi_E: K \to \mathbb{R}^N$.

For every nonzero tensor $T$ and every placement $x$ in $K$, the pulled-back price $H_N(T; Bx)$ lies in the fixed compact interval $[0, \sum_i b_i \|x_i\|]$. By **Tychonoff's theorem** ([Appendix E.2](../../appendices/E-math-toolboxes.md#e2-compactness-hahnbanach--extreme-points)), passing to a convergent subnet yields limiting prices $H(T; x)$ across all of $K$:
- Every congruence comparison eventually enters $\mathcal{C}$ with $1/q \to 0 \implies$ **isometry invariance**!
- Joint convexity and positive homogeneity pass directly to the limit.
- On any finite support $S \subset K$ of positive diameter, eventually $S \subset E$ so $B$ is isometric on $S$; by the Mean-Width Law (Chapter 2.2), $H_N(\Delta_S(2); BS) = W(BS) = W(S)$, and since the spectrum on $S$ is closed under pointwise limits, $F_S(T) = 2^{H(T; x)/W(S)}$ is a genuine spectral point on $S$! $\blacksquare$

### Immediate Bonus: Operator Contraction Bound
For a fixed nonzero $T$, $x \mapsto H(T; x)$ is a **seminorm** on $K^r$ modulo common translation. Even better, for *every* bounded linear operator $L: K \to K$:
$$H(T; Lx) \le \|L\|\, H(T; x)!$$
Why? By homogeneity we may assume $\|L\| \le 1$ (a contraction). By SVD ([Appendix A.6](../../appendices/A-linear-algebra-refresher.md#a6-svd-and-polar-decomposition-used-in-chapter-23)), restricting $L$ to a finite-dimensional span expresses it as a **convex combination of orthogonal maps**! Joint convexity + isometry invariance immediately give $H(T; Lx) \le H(T; x)$!

---

## 3. Payoff: Sharpness of the Crossing Exponent $\sqrt{t^2 + u^2}$

We end Part I by closing the loop back to Chapter 1.4! In Theorem 1.6, we saw that two crossing wires $E_{X_+ X_-}(d_X) E_{Y_+ Y_-}(d_Y)$ (with $\log_2 d_X \approx nt$, $\log_2 d_Y \approx nu$) can be written as $T_+ + T_-$ where both crossing flattening ranks are at most $2^{n\sqrt{t^2 + u^2} + o(n)}$. Can you do **any better** than $\sqrt{t^2 + u^2}$—even in the Zariski closure?

> **Corollary 2.5 (Sharp Crossing Exponent — `cor:crossing-sharp`):**  
> Over **every** field, the least common crossing rank $R_n$ satisfies
> $$\lim_{n \to \infty} \frac{\log_2 R_n}{n} = \sqrt{t^2 + u^2},$$
> even allowing membership in the Zariski closure over the algebraic closure!

![Orthonormal placement proving sharpness of the crossing exponent](../../figures/fig_2_3_crossing_sharpness.png)

**Proof (5 Lines in a Spectral Plane $\mathbb{R}^2$!):**
Place $X_\pm$ at $\pm e_1$ and $Y_\pm$ at $\pm e_2$ in a spectral Euclidean plane. The two-wire target costs $2n(t + u) + o(n)$. Suppose both flattening ranks were $\le 2^{n\rho}$ with $\rho < a = \sqrt{t^2 + u^2}$. Place the internal factorization centers at $\pm \varepsilon z_+$ and $\pm \varepsilon z_-$ where $z_\pm = (t e_1 \pm u e_2)/a$. Divided by $2n$, each summand's price is at most:
$$t\|e_1 - \varepsilon z_\pm\| + u\|\pm e_2 - \varepsilon z_\pm\| + \varepsilon\rho + o(1) = t + u - \varepsilon(a - \rho) + O(\varepsilon^2) + o(1) < t + u!$$
For small fixed $\varepsilon > 0$ and large $n$, ordinary-sum subadditivity (and the Zariski Closure Lemma!) contradicts the target price $2n(t+u)$! $\blacksquare$

---

## End of Part I — Where Do Spectral Flats Come From?

We have now proved **everything in Part I**: *if* spectral flats of every finite dimension exist over a field $k$, then Theorem 1.1 holds in full on any real Hilbert space $K$!

In **Units 3 and 4** (Parts II & III), we tackle **Theorem 1.2**: proving that spectral flats of every finite dimension *must* exist over every field—by turning the geometry into a spectacular theoretical computer science contradiction!

---

## Exercises

1. **Why $N \to \infty$ matters:** In Section 1, check how the Lipschitz constant $L \le N^{-1/2}\sum_i b_i \|x_i\|$ of $G \mapsto H_N(T; N^{-1/2} G x)$ scales with $N$, and verify why $\operatorname{Var}(f_x(G)) = O(N^{-1})$.
2. **SVD contraction check:** Write the $2 \times 2$ diagonal matrix $\operatorname{diag}(0.5, 0.2)$ explicitly as a convex combination of diagonal sign matrices $\operatorname{diag}(\pm 1, \pm 1)$.
3. **Crossing sharpness check:** In Corollary 2.5, verify the first-order Taylor expansion $t\|e_1 - \varepsilon z_+\| + u\|e_2 - \varepsilon z_+\| = t + u - \varepsilon \sqrt{t^2 + u^2} + O(\varepsilon^2)$ for $z_+ = (t e_1 + u e_2)/\sqrt{t^2 + u^2}$.
