# Chapter 3.2: Port Graphs: Nonlinear Expanders

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `port-graphs.tex` & `ports-appendix.tex`  
> **Prerequisites:** [Chapter 3.1](01-field-transfer-and-cube-exclusion.md), [Appendix B](../../appendices/B-discrete-math-asymptotics.md)  
> **Next:** [Chapter 3.3: Borrowed Wires (Catalysts) & Tagged Permutations](03-catalysts-and-tagged-permutations.md)

---

## Learning Goals
- Understand what it means for a field $F$ to **have ports**: a family of bounded-degree regular multigraphs satisfying a uniform **nonlinear Poincaré inequality** $\mathcal{V}(x) \le \gamma \mathcal{E}_G(x)$ for *every* embedding into any spectral space over $F$.
- See how **cube exclusion** forces a strict geometric gap $B_m \le (m - \eta)B_1$ on the finite Grassmannian $\mathcal{G}(\mathbb{F}_2^{2m}, m)$.
- Follow the Mendel–Naor / Reingold–Vadhan–Wigderson **balanced replacement product** that turns the Grassmannian gap into bounded-degree nonlinear expanders!

---

## 1. What Are Port Graphs? (Black-Box Contract)
- *[PSEUDO-TEXT]* Define edge energy $\mathcal{E}_G(x) = \frac{1}{|V|}\sum G_{ij} d(x_i,x_j)^2$ and vertex variance $\mathcal{V}(x) = \frac{1}{|V|^2}\sum d(x_i,x_j)^2$.
- **Why we need them in Part III:** When compressing a wire network, vertices merge and degrees blow up. Port graphs replace all-pairs demands at a vertex by a sparse bounded-degree graph while controlling squared wire distances!
- Regularization tricks: making port graphs loopless, power-of-two order, and fixed power-of-two degree.

## 2. Opening the Hood: From Cube Exclusion to Nonlinear Expanders
- *[PSEUDO-TEXT]* **Step 1 (Grassmannian gap, `lem:grassmann-gap`):** On $m$-subspaces of $\mathbb{F}_2^{2m}$ ($m > k+1$), averaging the CAT(0) quadrilateral inequality gives $B_{r+s} \le B_r + B_s \implies B_m \le m B_1$. At equality ($B_m = m B_1$), every quadrilateral is flat, which forces an isometric copy of the excluded cube $Q_{k+1}$! Compactness/ultralimit $\implies$ uniform gap $B_m \le (m - \eta)B_1$.
- **Step 2 (Sparse matrices on rapidly growing sets):** Iterate the Grassmannian fiber construction to get order $D^{m^j}$, row support $O_j(D)$, and Poincaré bound $C' \alpha^j$ with $\alpha < m$ (the Poincaré constant grows *slower* than the exponent governing vertex count!).
- **Step 3 (Balanced replacement product):** Mendel–Naor nonlinear spectral calculus + RVW replacement product converts this disparity into a uniform bound $\gamma$ at *fixed* degree!
- **[PLANNED FIGURE `fig_3_2_port_graph_poincare.png`]:** Visual contrast of a dense all-pairs clique vs. a sparse bounded-degree port graph preserving average pairwise squared distance.
