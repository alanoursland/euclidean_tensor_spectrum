# Chapter 1.4: Crossing Wires Force Euclidean Geometry

> **Status:** `Draft`  
> **Source:** `curvature.tex` (and `crossing-appendix.tex`)  
> **Prerequisites:** [Chapter 1.3](03-moving-indices-exterior-algebra.md), [Appendix A.5](../../appendices/A-linear-algebra-refresher.md), [Appendix E.3](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 2.1: Copying a Common Label & Submodularity](../02-mean-width-hilbert/01-copying-labels-and-submodularity.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- State and apply the **Shifted Crossing Identity (`thm:crossing`)** to decompose two crossing wires across opposite cuts.
- Prove **Norm Rigidity (`lem:norm`)**: any normed plane realized by spectral wire distances must obey the **parallelogram law** (come from an inner product!).
- Upgrade Busemann convexity to **CAT(0) nonpositive curvature** (**Theorem `thm:geometry`**: Hadamard spectral spaces).
- Follow the **Rectangle & Cube Filling** theorem—the exact geometric bridge to Unit 3's Cube Exclusion!

---

## 1. The Shifted Crossing Identity

Busemann convexity (Chapter 1.3) is a *linear* convexity inequality—it holds in **every** normed space (including $\ell_1$ and $\ell_\infty$!). To force **Euclidean** geometry and **CAT(0)** nonpositive curvature, we need a *quadratic* algebraic identity.

Consider four terminals $X_+, X_-, Y_+, Y_-$ carrying two crossing wires: $E_{X_+ X_-}(d_X)$ and $E_{Y_+ Y_-}(d_Y)$. Notice that across *either* cut $X_+ Y_+ \mid X_- Y_-$ or $X_+ Y_- \mid X_- Y_+$, the two-wire product has flattening rank $d_X d_Y \approx 2^{n(t + u)}$. Can we write it as a **sum of two tensors** $T_+ + T_-$ whose flattening ranks across the *opposite* cuts are strictly smaller—governed by the **Pythagorean** combination $\sqrt{t^2 + u^2}$?

> **Theorem 1.6 (Shifted Crossing — `thm:crossing`):**  
> Let $t, u > 0$, put $S = t^2 + u^2$, and pick any shift $-S < \delta < S$. There are integers $d_X, d_Y$ (depending on $n$) with $\log_2 d_X = nt + o(n)$ and $\log_2 d_Y = nu + o(n)$ such that over $\mathbb{Z}$ (hence over **every field** $k$):
> $$E_{X_+ X_-}(d_X) \, E_{Y_+ Y_-}(d_Y) = T_+ + T_-,$$
> where $T_+$ has flattening rank at most $2^{n\sqrt{S+\delta} + o(n)}$ across $X_+ Y_+ \mid X_- Y_-$, and $T_-$ has flattening rank at most $2^{n\sqrt{S-\delta} + o(n)}$ across $X_+ Y_- \mid X_- Y_+$.

![The two factorizations T_+ and T_- of the shifted crossing identity](../../figures/fig_1_4_crossing_cuts.png)

*(Where does $\sqrt{t^2 + u^2 \pm \delta}$ come from? Building on Anthropic and Khoruzhii, `crossing-appendix.tex` constructs $T_+$ and $T_-$ from two products of fermionic creation/annihilation operators in opposite orders below a quadratic energy cutoff; shifting the extracted coefficient trades energy $+\delta$ on one cut for $-\delta$ on the other!)*

Notice the geometric punchline: at $t = u = 1, \delta = 0$, the trivial cut rank exponent is $1 + 1 = 2$, while the crossing identity achieves **$\sqrt{1^2 + 1^2} = \sqrt{2} \approx 1.414$**—the exact diagonal of a unit square!

---

## 2. Norm Rigidity: Why Only Euclidean Norms Survive

Now place the four terminals at $+x, -x, +y, -y$ in a real normed plane $V$ whose finite subsets embed into spectral wire distances.

> **Lemma 1.7 (Norm Rigidity — `lem:norm`):**  
> Let $V$ be a real normed plane. If every finite subset of some nonempty open set in $V$ is realized (up to scale) by a spectral wire metric over $k$, then the norm on $V$ **comes from an inner product**!

### The Proof (Pushing Centers Apart)
Let $x, y$ be smooth unit vectors in $V$ with norm derivatives $f, g$ in the dual unit sphere ($\|f\|_* = \|g\|_* = 1$). We prove that for all $t, u > 0$:
$$\|tf + ug\|_*^2 + \|tf - ug\|_*^2 \le 2(t^2 + u^2).$$
Suppose this fails! Put $S = t^2 + u^2$ and $A_\pm = \|tf \pm ug\|_*$. Because $A_+^2 + A_-^2 > 2S$, we can pick a shift $\delta \in (-S, S)$ such that:
$$S - A_-^2 < \delta < A_+^2 - S \quad \Longleftrightarrow \quad \sqrt{S + \delta} < A_+ \;\text{ and }\; \sqrt{S - \delta} < A_-!$$
Let $z_\pm$ be unit vectors attaining $A_\pm = (tf \pm ug)(z_\pm)$. Now implement $T_+$ with internal factorization centers at $+\varepsilon z_+$ and $-\varepsilon z_+$, and $T_-$ with centers at $+\varepsilon z_-$ and $-\varepsilon z_-$:
- Starting both centers at the origin costs $t + u$ per half-diagram.
- Pushing the two centers apart by $\pm \varepsilon z_\pm$ **shortens** the outer wires at linear rate $\varepsilon A_\pm$, while the new internal wire of length $2\varepsilon$ costs only $\varepsilon \sqrt{S \pm \delta}$ per half-diagram!
- Therefore, divided by $2n\sigma$, the log price of $T_\pm$ is at most:
  $$t + u - \varepsilon\bigl(A_\pm - \sqrt{S \pm \delta}\bigr) + o(\varepsilon) < t + u!$$
- Both $T_+$ and $T_-$ are **strictly cheaper** than the target $E_{X_+ X_-}(d_X) E_{Y_+ Y_-}(d_Y)$ (which costs $t + u$), contradicting ordinary-sum subadditivity for large $n$!

![Why non-Euclidean norms violate subadditivity under the crossing identity](../../figures/fig_1_4_norm_rigidity.png)

By finite-dimensional convexity, smooth derivatives span the dual unit ball, so $\|a + b\|_*^2 + \|a - b\|_*^2 \le 2(\|a\|_*^2 + \|b\|_*^2)$ holds for *all* $a, b \in V^*$. By [Appendix A.5](../../appendices/A-linear-algebra-refresher.md#a5-inner-products-norms-and-the-parallelogram-law), this implies the parallelogram law on $V^*$, hence $V$ is Euclidean! $\blacksquare$

---

## 3. From Norm Rigidity to CAT(0) Curvature

Now we upgrade Busemann convexity on *any* complete geodesic spectral space $X$ to **CAT(0) nonpositive curvature**!

> **Theorem 1.8 (Curvature — `thm:geometry`):**  
> Every complete geodesic spectral space $X$ is **CAT(0)**. In particular, every spectral space embeds (with all prices unchanged) into a complete CAT(0) spectral space, called a **Hadamard spectral space**.

![CAT(0) comparison triangle and squared midpoint inequality](../../figures/fig_1_4_cat0_midpoint.png)

### The 2-Step Proof
1. **Linearly separating geodesics span a Euclidean sector:** Suppose two constant-speed geodesics $a(r), b(r)$ starting at $o$ satisfy $d(a(r), b(r)) = cr$ for all $r$. Define $H(u, v) = [a(u+v), b(u+v)]_{v/(u+v)}$. By Busemann convexity, $H$ maps affine segments to geodesics and pulls back a **seminorm** on the $(u, v)$-plane! By **Norm Rigidity (Lemma 1.7)**, that seminorm must be **Euclidean**!
2. **Zoom in at the midpoint (Tangent Cone):** Take any $x, y, z \in X$ and midpoint $m = [x, y]_{1/2}$. Rescale $X$ around $m$ by integers $j \to \infty$ and pass to a pointed metric ultralimit (Chapter 1.1). By Busemann convexity, the ratio $d(a(s), b(s))/s$ is nondecreasing, so its limit as $s \downarrow 0$ gives **linear separation** for the limiting rays from $m$!
   - By Step 1, the pairs $(mx, mz)$ and $(my, mz)$ form Euclidean sectors with angle cosines $u, v$.
   - Since $mx$ and $my$ point in opposite directions on one geodesic, the triangle inequality forces $u + v \le 0$.
   - Monotonicity of $d(\cdot,\cdot)/s$ gives $d(z, x)^2 + d(z, y)^2 \ge 2(A^2 + B^2) - 2AB(u+v) \ge 2(A^2 + B^2)$, which is precisely the **Squared Midpoint Inequality**:
     $$d(z, x)^2 + d(z, y)^2 \ge 2 d(z, m)^2 + \tfrac{1}{2} d(x, y)^2!$$

Iterating at dyadic fractions gives the full CAT(0) inequality and the **four-point quadrilateral inequality**:
$$d(A, C)^2 + d(B, D)^2 \le d(A, B)^2 + d(B, C)^2 + d(C, D)^2 + d(D, A)^2.$$

---

## 4. Filling Rectangles and Cubes

One last geometric consequence of CAT(0) curvature drives all of Unit 3:

> **Cube Filling:** If $2^d$ points in a Hadamard spectral space $X$ have the exact pairwise distances of the corners of a Euclidean $d$-cube $[0, L]^d$, then filling in the coordinates one by one via geodesic interpolation produces an **isometric convex copy of the solid Euclidean $d$-cube** inside $X$!

Why? On any Euclidean rectangle $ABCD$, quadrilateral equality forces a common diagonal midpoint $m$, which triggers the equality case of the squared midpoint inequality $\implies$ Euclidean sectors $\implies$ all cross-distances $d([A, B]_s, [D, C]_t)$ are exact Euclidean distances! Inducting coordinate-by-coordinate fills the entire cube.

---

## Exercises

1. **Killing the Hamming square:** Plug the 4-corner Hamming square from Chapter 0.2 (side lengths $1/2$, diagonals $1$) into the quadrilateral inequality $d(A,C)^2 + d(B,D)^2 \le d(A,B)^2 + d(B,C)^2 + d(C,D)^2 + d(D,A)^2$ and verify it fails by a factor of $2$.
2. **Testing $\ell_\infty$ directly:** In Figure 2 (right), take $x = (1, 0)$, $y = (0, 1)$, $z_+ = (1, 1)$ in $(\mathbb{R}^2, \|\cdot\|_\infty)$ with $t = u = 1, \delta = 0$. Compute $\|x - \varepsilon z_+\|_\infty + \|y - \varepsilon z_+\|_\infty + \varepsilon\sqrt{2}$ explicitly for $\varepsilon = 0.2$ and confirm it is strictly less than $2$!
3. **Quadrilateral inequality derivation:** Starting from the squared midpoint inequality on $AC$ with $z = B$ and $z = D$, plus $d(B, D)^2 \le (d(B,m) + d(m,D))^2 \le 2d(B,m)^2 + 2d(m,D)^2$, derive the four-point quadrilateral inequality in 3 lines.
