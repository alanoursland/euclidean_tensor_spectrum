# Appendix E: Just-in-Time Pure Math Toolboxes

> **Status:** `Draft`  
> **Tier:** 2 (1-Page Concise Toolboxes) — *Reference these whenever a pure-math tool pops up in Units 1–3.*

---

## E.1 Exterior Algebra & the Anticommutation Identity (Used in Ch. 1.3)

Fix a field $k$ and an integer $Q \ge 2$. You do **not** need differential forms to understand the exterior algebra $\bigwedge k^Q$—just think of **ordered subsets**!

- For $0 \le b \le Q$, the space $\bigwedge^b k^Q$ has dimension $R = \binom{Q}{b}$, with one basis vector
  $$e_{i_1} \wedge e_{i_2} \wedge \cdots \wedge e_{i_b} \qquad (1 \le i_1 < i_2 < \cdots < i_b \le Q)$$
  for every $b$-element subset of $\{1, \dots, Q\}$.
- Swapping any two adjacent vectors flips the sign ($v \wedge w = - w \wedge v$), and repeating a vector gives zero ($v \wedge v = 0$).
- **Creation operator $L_i: \bigwedge^b k^Q \to \bigwedge^{b+1} k^Q$:** Left wedge multiplication $L_i(v) = e_i \wedge v$.
- **Annihilation / contraction operator $D_j: \bigwedge^b k^Q \to \bigwedge^{b-1} k^Q$:** Removes $e_j$ with a sign depending on its position:
  $$D_j(e_{i_1} \wedge \cdots \wedge e_{i_b}) = \sum_{a=1}^b (-1)^{a-1} \delta_{j, i_a}\, e_{i_1} \wedge \cdots \wedge \widehat{e_{i_a}} \wedge \cdots \wedge e_{i_b}.$$

> **The Canonical Anticommutation Relation (CAR):**
> $$D_j L_i + L_i D_j = \delta_{ij} I.$$
> **2-line check:** Apply $D_j$ to $e_i \wedge v$: the $a=1$ term pulls out $e_i$ with coefficient $\delta_{ij}$ (leaving $\delta_{ij} v$), and the remaining terms ($a \ge 2$) pull out $e_j$ from $v$ with one extra sign flip (giving $-e_i \wedge D_j v$). Move $-L_i D_j v$ to the left!  
> Crucially, every matrix entry of $L_i$ and $D_j$ in the ordered-subset basis is $0, +1$, or $-1$, so this identity holds over $\mathbb{Z}$—and hence over **every field** (including characteristic $2$, where $-1 = +1$)!

---

## E.2 Compactness, Hahn–Banach & Extreme Points (Used in Ch. 1.1, 1.2, 2.3)

1. **Tychonoff's Theorem (Compactness of the Spectrum):**
   A product of closed bounded intervals $\prod_{\alpha} [a_\alpha, b_\alpha]$ is **compact** in the topology of pointwise convergence (every net has a convergent subnet; for countably many coordinates, every sequence has a convergent subsequence).
   - For a fixed finite site set $J$, every spectral point $F$ satisfies $0 \le F(T) \le R(T)$ for each tensor $T$, and the four spectral-point axioms are closed equations/inequalities. Therefore **the set of all spectral points on $J$ is compact**!

2. **Separating a Point from a Convex Cone (Hahn–Banach):**
   Suppose $P$ is a rational convex cone in a $\mathbb{Q}$-vector space $A$ such that $-1 \notin P$ and every element is sandwiched between integer bounds. If $z \notin P$, then we can extend the functional $\ell(1) = 1$ to a linear functional $\ell: A \to \mathbb{R}$ that is **nonnegative on $P$** and satisfies $\ell(z) \le 0$.

3. **Extreme Points Are Multiplicative (Krein–Milman Idea):**
   In the compact convex set of normalized positive linear functionals ("states": $\ell(1) = 1$, $\ell \ge 0$ on $P$), an **extreme point** cannot be written as a nontrivial convex combination $\lambda \ell_1 + (1-\lambda)\ell_2$. In Chapter 1.2, decomposing $\ell$ using $u = \frac{s}{1+s}$ and $v = \frac{1}{1+s}$ ($u + v = 1$) forces any extreme point $\ell$ to satisfy $\ell(sh) = \ell(s)\ell(h)$—turning a mere linear functional into a **multiplicative spectral point**!

---

## E.3 Metric Geometry, Ultralimits & CAT(0) Spaces (Used in Ch. 1.3, 1.4, 3.1)

- **Geodesic:** A constant-speed curve $\gamma: [0, 1] \to X$ with $d(\gamma(s), \gamma(t)) = |t - s|\, d(\gamma(0), \gamma(1))$. We write $[a, b]_t$ for the point at fraction $t$ along the geodesic from $a$ to $b$.
- **Busemann Convexity:** $d([a, b]_t, [c, e]_t) \le (1-t)d(a, c) + t d(b, e)$. (Proved in Ch. 1.3 via exterior-algebra joint convexity!)
- **CAT(0) / Hadamard Space:** A complete geodesic metric space where triangles are **no fatter than Euclidean triangles**. Equivalently, for every $x, y, z \in X$ and midpoint $m = [x, y]_{1/2}$, the **squared midpoint inequality** holds:
  $$d(z, x)^2 + d(z, y)^2 \ge 2 d(z, m)^2 + \tfrac{1}{2} d(x, y)^2.$$
  Consequences:
  - General $s \in [0, 1]$: $d(z, [x, y]_s)^2 \le (1-s)d(z,x)^2 + s d(z,y)^2 - s(1-s)d(x,y)^2$.
  - **Four-point quadrilateral inequality:** $d(A, C)^2 + d(B, D)^2 \le d(A, B)^2 + d(B, C)^2 + d(C, D)^2 + d(D, A)^2$.
- **Pointed Metric Ultralimit:** Think of a non-principal ultrafilter $\omega$ as a consistent way to pick a limit for *every* bounded sequence of real numbers simultaneously (no need to extract subsequences!). Given a sequence of pointed metric spaces $(X_n, o_n, d_n)$—for instance, zooming in by rescaling $d_n = n \cdot d$ at a point $o$—the **pointed ultralimit** takes sequences $(x_n)$ at bounded distance from $o_n$ with distance $d_\omega((x_n), (y_n)) = \lim_\omega d_n(x_n, y_n)$ (identifying distance-$0$ sequences). It lets us pass to tangent cones and blow-up flats cleanly!

---

## E.4 Convex Geometry & Support Functions (Used in Ch. 2.2)

For a compact convex set (such as a polytope) $K \subset \mathbb{R}^D$:
- **Support function:** $s_K(u) = \max_{x \in K} \langle u, x \rangle$ for $u \in \mathbb{R}^D$.
- **Minkowski sum:** $K + L = \{x + y : x \in K,\, y \in L\}$. Support functions turn Minkowski sums into ordinary addition:
  $$s_{K + L}(u) = s_K(u) + s_L(u), \qquad s_{tK}(u) = t s_K(u) \quad (t \ge 0).$$
- **Hausdorff distance:** $d_H(K, L) = \sup_{\|u\|=1} |s_K(u) - s_L(u)|$.
- **Mean width:** $W(K) = \sqrt{2\pi}\,\mathbb{E}\, s_K(G)$ ($G \sim N(0, I_D)$), which is linear under Minkowski sums ($W(K+L) = W(K) + W(L)$) and equals $\frac{1}{2}\operatorname{per}(K)$ for every planar convex polygon!

---

## E.5 Convex Conjugates & Bregman Divergence (Used in Ch. 3.4)

Let $f: [0, a] \to \mathbb{R}$ be a smooth, **strongly convex** potential function on a box of provisional prices $x \in [0, a]$.
- **Fenchel Conjugate (Dual Potential):** For an inventory vector $z$ and parameter $s > 0$:
  $$F_s(z) = \max_{0 \le x \le a} \bigl\{\langle z, x \rangle - s f(x)\bigr\}, \qquad x_s(z) = \operatorname{argmax}_{0 \le x \le a} \bigl\{\langle z, x \rangle - s f(x)\bigr\}.$$
  By the envelope theorem, $\nabla_z F_s(z) = x_s(z)$: the maximizer $x_s(z)$ gives the exact **marginal prices** of the inventory $z$!
- **Bregman Divergence:**
  $$\mathcal{D}_f(y, x) = f(y) - f(x) - \langle \nabla f(x), y - x \rangle \ge 0.$$
  It measures the gap between $f(y)$ and its linear tangent approximation at $x$. Because $f$ is strongly convex, $\mathcal{D}_f(y, x) \ge \frac{\mu}{2}\|y - x\|^2$—so forcing prices to move from $x$ to $x'$ creates a strictly positive drop in potential that pays for buying shortcut "probe" links in Chapter 3.4!
