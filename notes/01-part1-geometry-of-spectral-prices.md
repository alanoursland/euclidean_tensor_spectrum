# Notes on Part I: The Geometry of Spectral Prices

Source files: `intro.tex`, `prices.tex`, `curvature.tex`, `ew.tex`, `hilbert.tex` (in `openai-tensor-spectrum/build/`).

---

## High-Level Picture of Part I

Part I answers the first half of the paper: **Given Strassen's algebraic rules for tensor invariants, what geometry do they force?**

The chain of deductions is remarkably clean:
1. **Algebraic foundation (`prices.tex` §1):** A *spectral point* $F$ on a set of sites $J$ gives a *price* $H(T) = \log_2 F(T)$, turning binary wire prices $d(a,b) = H(E_{ab}(2))$ into a pseudometric. A *spectral space* is a metric space with compatible prices $H(T;x)$ on every finite subset.
2. **Geodesic extension & convexity (`prices.tex` §2):** Using Strassen's strict spectral comparison theorem, you can always insert a new site along any interval (geodesic extension) or at the center of a star. Using an exterior-algebra identity ($D_j L_i + L_i D_j = \delta_{ij} I$), tensor prices become **jointly convex** along simultaneous geodesics.
3. **Nonpositive curvature (`curvature.tex`):** A shifted *crossing identity* (decomposing two crossing wires into two tensors factoring across opposite cuts) forces any normed plane realized by wire distances to obey the **parallelogram law** (inner product!). Upgrading geodesic convexity via this norm rigidity proves every complete geodesic spectral space is **CAT(0)** (Hadamard spectral space).
4. **Mean-width law (`ew.tex`):** On any Euclidean flat $\mathbb{R}^D$ embedded in a spectral space, the price of a shared bit $\Delta_V(2)$ is forced to equal the normalized **mean width** $W(V)$ of its convex hull (e.g., half the perimeter for a planar polygon).
5. **Hilbert space & isometry invariance (`hilbert.tex`):** Assuming spectral flats exist in all finite dimensions (proved in Parts II–III), Gaussian concentration on high-dimensional frames + compactness produces a single **isometry-invariant**, translation-invariant, homogeneous, jointly convex spectral price system on any real Hilbert space $K$.

---

## Section-by-Section Technical Breakdown

### 1. The Calculus of Prices (`prices.tex`, §1)
- **Tensors on parties $J$:** Each party $j \in J$ has a finite-dimensional vector space over a field $k$.
  - **Restriction ($X \le Y$):** Local linear maps (one per party) map $Y \mapsto X$.
  - **Operations:** Tensor product $X \otimes Y$ (group factors per party) and direct sum $X \oplus Y$ (block-diagonal at every party). Up to mutual restriction, tensors form a commutative semiring.
  - **Diagonal tensor:** $\Delta_J(r) = \sum_{s=1}^r \bigotimes_{j \in J} e_s$ acts as the integer $r$ in the semiring.
  - **Wire:** $E_{ab}(q) = \Delta_{\{a,b\}}(q)$ shares a $q$-valued label between sites $a$ and $b$.
- **Spectral point $F$:** Monotone under restriction, $F(0)=0$, $F(1)=1$, $F(X\otimes Y) = F(X)F(Y)$, $F(X\oplus Y) = F(X)+F(Y)$.
  - Example: matrix rank across any nontrivial cut of $J$.
  - Compactness: spectral points form a compact space in the pointwise topology (bounded by tensor rank $R(T)$).
- **Price $H(T) = \log_2 F(T)$:** Additive on tensor products, non-increasing under local maps, $H(0) = -\infty$.
  - $\delta(S) = H(\Delta_S(2))$, $d(a,b) = H(E_{ab}(2))$.
  - $H(\Delta_S(q)) = \delta(S)\log_2 q$.
  - **Triangle inequality:** Contracting two wires $E_{ab}(2)$ and $E_{bc}(2)$ at $b$ yields $E_{ac}(2)$, so $d$ is a pseudometric.
  - **Spanning tree bound:** $\operatorname{diam}(S) \le \delta(S) \le \sum_{ab \in \text{tree}} d(a,b)$.
  - **Transport / Lipschitz bound:** Moving index $i$ of dimension $q_i$ from $x_i$ to $y_i$ changes price by at most $\sum_i d(x_i, y_i) \log_2 q_i$.
- **Spectral space:** A metric space with compatible prices $H(T;x)$ such that on every finite set $S$ of positive diameter, $H(T;x) = \delta(S)\log_2 F_S(T)$ for a single spectral point $F_S$.
  - **Normalization on subsets:** Proved by expanding $(U \oplus V)^{\otimes n}$ into binomial blocks and taking $1/(en)$-th powers as $n \to \infty$.
  - **Ordinary sum bound:** $H(\sum_i T_i) \le \max_i H(T_i) + \delta(S)\log_2 \#\{i\}$. (Crucial because ordinary sum is a restriction of direct sum!)
  - **Zariski closure lemma:** If $H(U;x) \le B$ on a set $\mathcal{A}$, it holds on its Zariski closure (polynomial degree growth $\binom{n+D-1}{D-1}$ washes out when dividing by $n$).
- **Limits:** Metric completion and pointed metric ultralimits preserve spectral space structure.
- **Strassen's Strict Spectral Comparison (Lemma 1.2):** If $F(X) < F(Y)$ at every spectral point, then $\exists K \ge 1$ such that $K Y^m \ge X^m$ for all $m \ge 1$.
  - Proved self-containedly via localization of the tensor semiring, Hahn–Banach / transfinite extension of positive linear functionals, and Krein–Milman-style extreme point selection!
- **Field transfer (Lemma 1.3):** For $k \subseteq K$, the possible joint spectral values on tensors over $k$ are identical over $k$ and $K$.

### 2. Geodesic Extension (`prices.tex`, §2)
- **Exact extension (Theorem 2.1):**
  1. Given $a \ne b$ and $\lambda_a + \lambda_b = d_F(a,b)$, you can add a new party $p$ extending $F$ with $d_{F'}(a,p) = \lambda_a$ and $d_{F'}(p,b) = \lambda_b$.
  2. **Star duality:** For weights $w_i \ge 0$, the max amortized price $g_F(w) = \sup_{h,T} \frac{\log_2 F(T)}{h}$ of tensors of local dimensions $2^{hw_i}$ equals $\min_{F' \text{ extends } F} \sum_i w_i d_{F'}(p,i)$.
  - Proved by contradiction using Strict Spectral Comparison on monomials in the generators.
- **Relocating one index (Lemma 2.2):** On the exterior algebra $\bigwedge k^Q$, creation $L_i$ and annihilation/contraction $D_j$ satisfy the CAR (canonical anticommutation relation):
  $$D_j L_i + L_i D_j = \delta_{ij} I$$
  This works over $\mathbb{Z}$ (hence any characteristic!). Using exterior degrees $b, b\pm 1$ tunes the wire ratios $R_\pm / R = Q^{\pm s + o(1)}$, yielding log-convexity along a geodesic: $F(T_C) \le F(T_A)^{1-u} F(T_B)^u$.
- **Joint convexity (Proposition 2.3):** Moving *multiple* indices simultaneously along geodesics is jointly convex under *any* coupling $\mu$ with the right marginals: $H(T; z) \le \mathbb{E}_\mu H(T; x)$.
  - Proved by recursively splitting $T^{\otimes n}$ using the exterior identity to narrow the variation of coordinate differences until the upper-bound table is nearly additive ($c_0 + \sum_i f_i(x_i)$), where all couplings have the same expectation!
- **Corollary (Geodesic extension):** Every spectral space embeds into a complete uniquely geodesic spectral space (Busemann convex: $d([a,b]_t, [c,e]_t) \le (1-t)d(a,c) + t d(b,e)$).

### 3. Crossing Decompositions to Nonpositive Curvature (`curvature.tex`)
- **Shifted crossing identity (Theorem 3.1):** Over $\mathbb{Z}$ (hence every field), two crossing wires $E_{X_+X_-}(d_X) E_{Y_+Y_-}(d_Y)$ with $\log_2 d_X \approx nt$, $\log_2 d_Y \approx nu$ decompose as $T_+ + T_-$ whose flattening ranks across the two cuts $X_+Y_+ \mid X_-Y_-$ and $X_+Y_- \mid X_-Y_+$ are at most $2^{n\sqrt{S+\delta}+o(n)}$ and $2^{n\sqrt{S-\delta}+o(n)}$, where $S = t^2 + u^2$ and $-S < \delta < S$.
  - Built from fermionic operators with an energy cutoff (building on Anthropic / Khoruzhii).
- **Norm rigidity (Lemma 3.2):** Any normed plane whose finite subsets embed into a spectral wire metric MUST be Euclidean (satisfy the parallelogram law).
  - *Intuition:* Place $X_\pm$ at $\pm x$ and $Y_\pm$ at $\pm y$. If the dual norm violates $\|tf+ug\|_*^2 + \|tf-ug\|_*^2 \le 2(t^2+u^2)$, you can choose $\delta$ and push the two internal factorization centers apart by $\pm \varepsilon z_\pm$ to strictly save cost on *both* $T_+$ and $T_-$, contradicting subadditivity!
- **CAT(0) Curvature (Theorem 3.3):** Every complete geodesic spectral space is **CAT(0)** (Hadamard spectral space):
  $$d(z,x)^2 + d(z,y)^2 \ge 2d(z,m)^2 + \tfrac{1}{2}d(x,y)^2$$
  - Proved by taking a tangent cone (pointed ultralimit rescaled by $j \to \infty$) at the midpoint $m$, where linear separation spans a normed sector; norm rigidity forces that sector to be Euclidean!
- **Filling rectangles & cubes:** Corners with the distances of a Euclidean cube span an isometric convex cube inside the Hadamard spectral space. (Key geometric tool for Part II's cube exclusion!)

### 4. Mean Width on Euclidean Flats (`ew.tex`)
- **Homogenization (Lemma 4.1):** On a spectral flat $\mathbb{R}^D$, taking $t \to \infty$ of $H(T; tx)/t$ produces a translation-invariant, jointly convex, positively homogeneous price system with the same wire distances.
- **Copying a common label (Proposition 4.2):** If $T$ already carries a shared $q$-valued label on $I$, copying it to $z$ costs at most $(\delta(I\cup\{z\}) - \delta(I))\log q$.
  - Proved via an ingenious polynomial interpolation + quadratic degeneration (weight $(g-h)^2$ and $\sum(v_j - v_1)^2$) + Zariski closure!
  - Implies $\delta$ is **submodular** on intersecting sets.
  - Using Behrend's 3-AP-free set construction on a triangle of wires gives $2\delta(\{a,b,z\}) \le d(a,b)+d(b,z)+d(z,a)$ (half-perimeter upper bound!).
- **Mean-width law (Theorem 4.3):** On any spectral flat $\mathbb{R}^D$, $\delta(V) = W(V) = \sqrt{2\pi}\,\mathbb{E} \max_{x \in V} \langle G, x \rangle$.
  - *Proof sketch:*
    1. Convexity $\implies \delta$ depends only on the convex hull $K$.
    2. Joint convexity $\implies$ subadditive under Minkowski sums $\delta(K+L) \le \delta(K) + \delta(L)$ (hence Hausdorff-Lipschitz).
    3. Submodularity + telescoping $\implies$ exact additivity for segments: $\delta(K + [0,v]) = \delta(K) + |v|$.
    4. For a triangle $T$, $T + (-T)$ is the Minkowski sum of its 3 edges, so segment additivity + half-perimeter bound traps $\delta(K+T) = \delta(K) + W(T)$.
    5. Triangle support functions span a dense subspace of $C(\mathbb{S}^{D-1})$ (Lemma 4.4, proved via signed measures + Gaussian smoothing + Hahn–Banach), so $\delta(K) = W(K)$ for all polytopes!

### 5. Isometry-Invariant Prices on Hilbert Space (`hilbert.tex`)
- **Theorem 5.1:** Given spectral flats in every finite dimension $N$, there is a single compatible price system on any real Hilbert space $K$ that is isometry-invariant, translation-invariant, jointly convex, and homogeneous.
  - *Proof:* Embed a finite subspace $E$ into $\mathbb{R}^N$ via a random Gaussian matrix $A = G/\sqrt{N}$. By Gaussian Poincaré inequality ($\operatorname{Var} f(G) \le \frac{\pi^2}{8} L^2$), $H_N(T; Ax)$ concentrates around its expectation (which is rotation-invariant!). Polar decomposition $J = A(A^*A)^{-1/2}$ gives an isometry matching all finite congruence comparisons up to $\varepsilon$. Tychonoff compactness over all finite families $(E, \mathcal{C}, q)$ produces the global Hilbert space system.
- **Bonus:** Any bounded linear operator $L: K \to K$ satisfies $H(T; Lx) \le \|L\| H(T; x)$ (via SVD as a convex combination of orthogonal maps).
- **Sharpness of crossing exponent:** The Euclidean plane proves the crossing rank exponent $\sqrt{t^2+u^2}$ is sharp over every field!

---

## Teaching & Intuition Notes for Part I
- **Best visual hook:** Figure 1 (triangle with 1 shared bit costing $P/2$ vs. 3 independent bits costing $P$). Immediately shows why this isn't just "sum of edge weights" or "minimum cut".
- **Why matrix rank across cuts fails:** The 4-corner square example from `intro.tex` (horizontal wire $U$ + vertical wire $V$): geometric mean of cut ranks fails additivity on $U \oplus V$ ($\sqrt{3\cdot 3} = 3 \ne 2\sqrt{2}$). That's *why* Strassen's spectrum is needed!
- **Recurring magic trick:** Raising to the $n$-th tensor power $T^{\otimes n}$ and taking $\frac{1}{n}\log_2$ washes away polynomial overhead (like binomial coefficients, Zariski closure dimensions, or ordinary-sum counts). This is the "asymptotic" in *asymptotic spectrum*.
