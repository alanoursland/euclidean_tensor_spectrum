# Appendix F: Notation & Glossary

> **Status:** `Draft`

---

## Watch Out for the Part I $\to$ Part II–III Notation Shift!
| Symbol | Meaning in Part I (Units 0–2) | Meaning in Parts II–III (Units 3–4) |
| :--- | :--- | :--- |
| $k$ | Ground field (arbitrary) | **Largest realized spectral flat dimension** ($k \ge 1$) |
| $F$ | A spectral point $F(T)$ | **Finite prime field** $\mathbb{F}_p$ (and $\mathbb{F}$ in Ch. 4.1) |
| $K$ | Real Hilbert space (or polytope $K \subset \mathbb{R}^D$) | Number of external pairs per direction (Ch. 4.4) |

---

## Core Symbols & Definitions

### Algebraic & Spectral Primitives (Units 0–1)
- **$J$:** Finite set of sites (parties), $|J| \ge 2$.
- **$X \le Y$ (Restriction):** $X$ is obtained from $Y$ by applying one local linear map per site.
- **$X \otimes Y$, $X \oplus Y$, $X + Y$:** Tensor product (parallel), direct sum (block-diagonal at every site), ordinary sum (entrywise sum in the same ambient space; always obeys $X + Y \le X \oplus Y$).
- **$\Delta_S(q)$:** Shared $q$-valued label on site set $S$: $\sum_{j=1}^q \bigotimes_{s \in S} e_j$.
- **$E_{ab}(q) = \Delta_{\{a,b\}}(q)$:** A $q$-dimensional **wire** between sites $a$ and $b$.
- **$R(T)$:** Tensor rank of $T$ (minimum number of simple tensors summing to $T$).
- **$F(T)$:** A Strassen **spectral point** (monotone, $F(0)=0, F(1)=1$, multiplicative on $\otimes$, additive on $\oplus$).
- **$H(T; x)$:** **Spectral price** of tensor $T$ at placement $x = (x_1, \dots, x_r)$ (scaled $\log_2 F_S(T)$, with $H(0) = -\infty$).
- **$\delta(S) = H(\Delta_S(2))$, $d(a, b) = H(E_{ab}(2))$:** Binary diagonal price and wire pseudometric.
- **$[a, b]_t$:** Unique geodesic interpolation point at fraction $t \in [0, 1]$ from $a$ to $b$.
- **$L_i, D_j$:** Exterior creation and contraction operators on $\bigwedge^b k^Q$, satisfying $D_j L_i + L_i D_j = \delta_{ij} I$.

### Geometry & Mean Width (Units 1–2)
- **Hadamard spectral space:** A complete **CAT(0)** geodesic spectral space (obeys the squared midpoint inequality $d(z,x)^2 + d(z,y)^2 \ge 2d(z,m)^2 + \frac{1}{2}d(x,y)^2$).
- **Spectral flat:** An isometric copy of Euclidean space $\mathbb{R}^D$ equipped with compatible spectral prices whose binary wire distances equal Euclidean lengths.
- **$s_K(u) = \max_{x \in K} \langle u, x \rangle$:** Support function of a convex polytope $K \subset \mathbb{R}^D$.
- **$W(K) = \sqrt{2\pi}\,\mathbb{E}\, s_K(G)$ ($G \sim N(0, I_D)$):** Normalized **Gaussian mean width** of $K$ (equals segment length on segments, and $\frac{1}{2}\operatorname{per}(K)$ on planar convex polygons).

### Cube Exclusion, Expanders & Catalytic Routing (Unit 3)
- **$Q_{k+1} = \{0, 1\}^{k+1}$:** Corners of the unit Euclidean $(k+1)$-cube (uniformly excluded when $k$ is the largest flat dimension).
- **$\mathcal{E}_G(x), \mathcal{V}(x)$:** Graph edge energy $\frac{1}{|V|}\sum G_{ij} d(x_i,x_j)^2$ and vertex variance $\frac{1}{|V|^2}\sum d(x_i,x_j)^2$.
- **Port graphs:** Bounded-degree regular multigraphs satisfying a uniform nonlinear Poincaré inequality $\mathcal{V}(x) \le \gamma \mathcal{E}_G(x)$ in every spectral space over $F$.
- **$\operatorname{Tag}(h, w)$:** Tagged-permutation tensor on $n = 2^h$ records with $h$-bit addresses and $w$-bit payloads.
- **$I_X, h_X, D$:** Borrowed **catalyst** identity wires between $\pm e_j$, their through-price $h_X = 2\sum b_j$, and the **approximation gap** $D$ ($H(X - f \otimes I_X) \le h_X - D$).
- **$\mathcal{D}_f(y, x)$:** Bregman divergence $f(y) - f(x) - \langle \nabla f(x), y - x \rangle$ of a strongly convex potential $f$.
- **$r(a), r_*, r_\infty$:** Width-profile overhead exponent for $\operatorname{Tag}(h, \lceil h^a \rceil)$ ($r_* = r(1)$).

### Compression, Spectral Lens & Diagonalization (Unit 4)
- **$\|b\|_p^2, \|c\|_q^2$:** Dual quadratic wire-width energies $\sum b_e^2/p_e$ and $\sum c_e^2/q_e$ in motif conversion.
- **Tick:** A bounded-size ($V = 2^w$) trivalent bit network representing a capped universal weighted Word RAM computation, with $P$ open **pins**.
- **Spectral Lens:** A $k$-dimensional grid $\{3, 6, \dots, 3g\}^k$ splicing catalyst rails across $g$ cells to far-away foci $\pm R e_j$ ($R \ge 8g$), dividing open catalyst ports per copy by $g$.
- **$Z(a), \widehat{Z}(a)$:** Exact grid tensor vs. accelerated grid tensor (substituting compressed network $X$ at each cell) wired by controller program $a$.
