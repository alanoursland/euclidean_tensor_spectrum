# Chapter 2.2: The Mean-Width Law

> **Status:** `Draft`  
> **Source:** `ew.tex` (§2.2)  
> **Prerequisites:** [Chapter 2.1](01-copying-labels-and-submodularity.md), [Appendix C.2](../../appendices/C-probability-and-gaussians.md), [Appendix E.4](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 2.3: From Finite Flats to Hilbert Space](03-from-flats-to-hilbert-space.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- Compute the **normalized Gaussian mean width** $W(K)$ for segments, triangles, planar polygons, and cubes.
- Follow every step of **Theorem 2.3 (`thm:flatlaw`)**: on *any* spectral flat $\mathbb{R}^D$, the price of a shared binary label on a finite set $V$ is **forced** to equal $W(V)$!
- Appreciate the centerpiece geometric trick: $T + (-T) = [0, e_1] + [0, e_2] + [0, e_3]$ locks in exact additivity on triangles, and triangle density on $\mathbb{S}^{D-1}$ locks in *all* polytopes!

---

## 1. Support Functions & Normalized Mean Width

For any nonempty polytope (convex hull of a finite set) $K \subset \mathbb{R}^D$, its **support function** is
$$s_K(u) = \max_{x \in K} \langle u, x \rangle \qquad (u \in \mathbb{R}^D).$$
In any unit direction $u \in \mathbb{S}^{D-1}$, the shadow (orthogonal projection) of $K$ onto the line spanned by $u$ has length $s_K(u) + s_K(-u)$.

The **mean width** $W(K)$ averages these shadow lengths uniformly over all directions, normalized so that a line segment has mean width equal to its own length. Using a standard Gaussian vector $G \sim N(0, I_D)$ ([Appendix C.2](../../appendices/C-probability-and-gaussians.md#c2-standard-gaussian-vectors-g-sim-n0-i_d)):
$$W(K) = \sqrt{2\pi}\,\mathbb{E}\, s_K(G) = \int_{\mathbb{S}^{D-1}} s_K(u)\, d\sigma_D(u).$$

### Concrete Examples
- **Singleton:** $W(\{x\}) = 0$.
- **Segment $[0, v]$:** $W([0, v]) = \sqrt{2\pi}\,\|v\|\,\mathbb{E}[(G_1)_+] = \|v\|$.
- **Any planar convex polygon $K$:** Pick any direction $u$. Between the two vertices of $K$ achieving the minimum and maximum projection onto $u$, the boundary of $K$ splits into two monotone chains. Walking along *both* chains covers the projected width **twice**, so:
  $$s_K(u) + s_K(-u) = \frac{1}{2} \sum_{\text{edge } e} |\langle u, e \rangle|.$$
  Averaging over $G \sim N(0, I_2)$ and using $\sqrt{2\pi}\,\mathbb{E}|G_1| = 2$ gives:
  $$W(K) = \frac{\sqrt{2\pi}}{4} \sum_e \mathbb{E}|\langle G, e \rangle| = \frac{1}{2} \sum_e \|e\| = \frac{1}{2}\operatorname{per}(K)!$$

![Mean width of a planar convex polygon equals half its perimeter](../../figures/fig_2_2_mean_width_projections.png)

---

## 2. Theorem 2.3: The Mean-Width Law (`thm:flatlaw`)

> **Theorem 2.3 (Mean Width of a Shared Label — `thm:flatlaw`):**  
> Suppose $\mathbb{R}^D$ embeds isometrically into a spectral space. Then for **every** nonempty finite set $V \subseteq \mathbb{R}^D$, the price of its binary shared-label diagonal is
> $$\delta(V) = W(V),$$
> and consequently $H(\Delta_V(q)) = W(V)\log_2 q$.

### The 5-Step Proof (One of the Cleanest Proofs in the Paper!)

Assume first that $\delta$ is **positively homogeneous** ($\delta(tK) = t\delta(K)$ for $t > 0$); we will remove that assumption in Step 6!

#### Step 1 — Convex Hull Invariance
Fix $V$ and consider the price of $\Delta_V(2)$ with one extra copy of the label placed at $z$. By joint convexity (Chapter 1.3), this is a convex function of $z$. At every vertex $v \in V$, the extra leg can be copied locally for free, giving value $\delta(V)$. Therefore everywhere inside $K = \operatorname{conv}(V)$, the price is $\le \delta(V)$ (and discarding the leg gives $\ge \delta(V)$). Hence **$\delta(V)$ depends only on the convex hull $K$**, so we write $\delta(K)$.

#### Step 2 — Minkowski Subadditivity & Hausdorff Lipschitz
List the vertices $(x_i)$ of $K$ and $(y_j)$ of $L$. Take a single diagonal with one leg for each pair $(i, j)$:
- Placing leg $(i, j)$ at $x_i$ gives convex hull $K$ (price $\delta(K)$).
- Placing leg $(i, j)$ at $y_j$ gives convex hull $L$ (price $\delta(L)$).
- Placing leg $(i, j)$ at the **midpoint** $\frac{1}{2}(x_i + y_j)$ gives convex hull $\frac{1}{2}(K + L)$!

By **joint convexity** and **homogeneity**, $\frac{1}{2}\delta(K + L) = \delta(\frac{1}{2}(K+L)) \le \frac{1}{2}\delta(K) + \frac{1}{2}\delta(L)$, i.e.:
$$\delta(K + L) \le \delta(K) + \delta(L)!$$
Because any two polytopes within Hausdorff distance $\varepsilon$ satisfy $K \subseteq L + \varepsilon [-1,1]^D$ and $L \subseteq K + \varepsilon [-1,1]^D$, Minkowski subadditivity immediately makes $\delta$ **Lipschitz continuous in Hausdorff distance**!

#### Step 3 — Exact Additivity on Segments
For any polytope $K$ (vertex set $S$) and vector $v$, build $K + [0, mv]$ by adjoining $S + jv$ step by step for $j = 1, \dots, m$. At step $j$, the overlap contains $S + (j-1)v$, so **submodularity** (Proposition 2.2) + translation invariance give:
$$m\|v\| \le \delta(K + [0, mv]) \le \delta(K) + m\bigl(\delta(K + [0, v]) - \delta(K)\bigr).$$
(The left inequality just picks two points at distance $m\|v\|$!) Divide by $m$ and let $m \to \infty$: $\delta(K + [0, v]) \ge \delta(K) + \|v\|$. Combined with Step 2 ($\le$), we get **exact segment additivity**:
$$\delta\bigl(K + [0, v]\bigr) = \delta(K) + \|v\|.$$

#### Step 4 — Exact Additivity on Triangles (The Geometric Gem!)
Let $T$ be any nondegenerate triangle with oriented edge vectors $e_1, e_2, e_3$. By Behrend's bound (Chapter 2.1), $\delta(T) \le \frac{1}{2}\operatorname{per}(T) = W(T)$, and similarly $\delta(-T) \le W(T)$.

Now look at the Minkowski sum $T + (-T)$:

![T + (-T) equals the Minkowski sum of the three edge segments of T](../../figures/fig_2_2_triangle_minkowski.png)

Up to translation, **$T + (-T)$ is literally the Minkowski sum of the three edge segments $[0, e_1] + [0, e_2] + [0, e_3]$**! Applying Step 3 three times, and then Step 2 + Behrend's bound:
$$\delta(K) + 2W(T) = \delta\bigl(K + T + (-T)\bigr) \le \delta(K + T) + \delta(-T) \le \delta(K + T) + W(T) \le \delta(K) + 2W(T)!$$
Both ends are **identical**, trapping every inequality at **equality**! Thus:
$$\delta(K + T) = \delta(K) + W(T) \qquad \text{for every polytope } K \text{ and every triangle } T!$$

#### Step 5 — Density of Triangle Support Functions $\implies$ All Polytopes
A classic theorem of Schneider (proved self-containedly in `ew.tex`, Lemma `lem:triangle-density`, via signed measures on $\mathbb{S}^{D-1}$, Gaussian smoothing $b(a) = \mathbb{E}|G_1 + a|$, and Hahn–Banach) states that **linear combinations of triangle support functions are uniformly dense in $C(\mathbb{S}^{D-1})$**.

Approximate $s_K$ within $\varepsilon$ uniformly on $\mathbb{S}^{D-1}$ by $s_{P_+} - s_{P_-}$, where $P_+$ and $P_-$ are finite Minkowski sums of scaled triangles! Then $K + P_-$ and $P_+$ lie within Hausdorff distance $\varepsilon$. By Step 2 (Hausdorff Lipschitz), Step 4 (exact triangle additivity for $\delta$), and linearity of $W$:
$$\bigl|\delta(K) - W(K)\bigr| = \bigl|(\delta(K + P_-) - \delta(P_+)) - (W(K + P_-) - W(P_+))\bigr| = O(\varepsilon) \xrightarrow{\varepsilon \to 0} 0!$$

#### Step 6 — Removing the Homogeneity Assumption
For the *original* (possibly non-homogeneous) price $\delta$ on $\mathbb{R}^D$, convexity makes $t \mapsto \delta(tK)/t$ **nondecreasing** in $t > 0$. Both limits $t \downarrow 0$ and $t \to \infty$ define homogeneous spectral price systems with the same wire distances! By Steps 1–5, **both** endpoint limits equal $W(K)$—trapping $\delta(K) = \delta(1 \cdot K)/1 = W(K)$! $\blacksquare$

---

## Exercises

1. **Compute $W(K)$ for cubes:** Using $W([0, e_1] + \dots + [0, e_D]) = \sum_{i=1}^D W([0, e_i])$, compute $W([0, 1]^D)$ in one line! (Check: for the unit square $[0,1]^2$, half the perimeter is $4/2 = 2$; for the unit 3-cube $[0,1]^3$, $W([0,1]^3) = 3$!)
2. **Free copying inside the convex hull:** Use Theorem 2.3 and Proposition 2.2 to show that if a tensor on $\mathbb{R}^D$ already carries a shared label on $I$, copying it to *any* point $z \in \operatorname{conv}(I)$ leaves the price completely unchanged.
3. **Why $T + (-T)$ works:** For a triangle with vertices $0, u, v$, list all $3 \times 3 = 9$ pairwise differences $a - b$ ($a, b \in \{0, u, v\}$) and compare them with the vertices of $[0, u] + [0, v - u] + [0, -v]$ shifted by $v$.
