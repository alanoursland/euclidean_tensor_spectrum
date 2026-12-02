# Chapter 3.2: Port Graphs: Nonlinear Expanders

> **Status:** `Draft`  
> **Source:** `port-graphs.tex` & `ports-appendix.tex`  
> **Prerequisites:** [Chapter 3.1](01-field-transfer-and-cube-exclusion.md), [Appendix B.4](../../appendices/B-discrete-math-asymptotics.md)  
> **Next:** [Chapter 3.3: Borrowed Wires (Catalysts) & Tagged Permutations](03-catalysts-and-tagged-permutations.md)

---

## Learning Goals
By the end of this chapter, you will understand:
- **The Black-Box Contract** of a field that **has ports** (`def:ports`): bounded-degree regular graphs obeying a uniform **nonlinear Poincaré inequality** $\mathcal{V}(x) \le \gamma \mathcal{E}_G(x)$ for *every* embedding into any spectral space over $F$.
- **Why** Unit 4's wire-network compression needs port graphs (to restore bounded vertex degree!).
- **Under the Hood:** How $(k+1)$-cube exclusion yields a strict gap $B_m \le (m - \eta)B_1$ on the finite Grassmannian $\mathcal{G}(\mathbb{F}_2^{2m}, m)$, and how Mendel–Naor nonlinear spectral calculus + the Reingold–Vadhan–Wigderson balanced replacement product turns that gap into bounded-degree port graphs!

---

## 1. Black-Box Contract: What Are Port Graphs?

Let $G$ be the normalized adjacency matrix (a symmetric stochastic matrix) of a regular undirected multigraph on a finite vertex set $V$. Given any placement $x: V \to X$ into a spectral space $(X, d)$ over $F$, define:
- **Edge energy** (average squared length of a random edge of $G$):
  $$\mathcal{E}_G(x) = \frac{1}{|V|} \sum_{i, j \in V} G_{ij}\, d(x_i, x_j)^2.$$
- **Vertex variance** (average squared distance between two independent uniform vertices):
  $$\mathcal{V}(x) = \frac{1}{|V|^2} \sum_{i, j \in V} d(x_i, x_j)^2.$$

> **Definition 3.2 (Port Graphs — `def:ports`):**  
> A field $F$ **has ports** if there is a family of regular, symmetric multigraphs of **unbounded order** and **bounded degree**, and a single constant $\gamma > 0$, such that
> $$\mathcal{V}(x) \le \gamma \, \mathcal{E}_G(x)$$
> for **every** graph $G$ in the family and **every** placement $x$ into any spectral space over $F$.

![Dense all-pairs demands vs. sparse bounded-degree port graph](../../figures/fig_3_2_port_graph_poincare.png)

> **Why We Need This in Chapter 4.1:**  
> During wire-network compression, merging vertices creates high-degree hubs with all-pairs wire demands (proportional to $\mathcal{V}(x)$). By Theorem `thm:conversion` (Chapter 4.1), a uniform quadratic metric inequality $\mathcal{V}(x) \le \gamma \mathcal{E}_G(x)$ automatically compiles into an exact wire-replacement identity that replaces the dense hub with a **sparse bounded-degree port graph** $G$! (Simple duplication & double-cover tricks also make the port graphs loopless, of arbitrarily large power-of-two order, and of one fixed power-of-two degree.)

> **Proposition 3.3 (`lem:ports`):**  
> If a finite field $F$ has a largest spectral flat dimension $k$, then **$F$ has ports**!

---

## 2. Opening the Hood: From Cube Exclusion to Nonlinear Expanders

In Euclidean space, standard Ramanujan/expander graphs satisfy $\mathcal{V}(x) \le \gamma \mathcal{E}_G(x)$ because of their linear spectral gap. Here, our target space $X$ is an arbitrary **nonlinear CAT(0) spectral space** over $F$—linear eigenvalues do not apply! Instead, the proof adapts the **nonlinear spectral calculus** of Mendel and Naor (and the **balanced replacement product** of Reingold–Vadhan–Wigderson) in three clean steps:

### Step 1: A Strict Gap on the Finite Grassmannian (`lem:grassmann-gap`)
Fix a power of two $m > \ell = k + 1$, let $W = \mathbb{F}_2^{2m}$, and let $\mathcal{G}$ be the **Grassmannian** of all $m$-dimensional subspaces of $W$. (Note: $\mathbb{F}_2$ here just indexes the graph vertices; the target spectral space $X$ is over our coefficient field $F$!)

For any map $x: \mathcal{G} \to X$, let $B_r$ be the average squared distance $d(x_U, x_V)^2$ over ordered pairs $(U, V)$ with $\dim(U + V) = m + r$. Thus $B_1$ averages over **adjacent** subspaces ($\dim(U \cap V) = m - 1$), while $B_m$ averages over **complementary** subspaces ($U \cap V = \{0\}$).

1. **Quadrilateral bound gives $B_m \le m B_1$:** Pick direct-sum subspaces $K, R_0, R_1, S_0, S_1$ of dimensions $m - r - s, r, r, s, s$. The four subspaces $K + R_i + S_j$ ($i, j \in \{0, 1\}$) form a quadrilateral in $X$. Averaging the CAT(0) quadrilateral inequality (Chapter 1.4) over all automorphisms of $W$ yields:
   $$B_{r + s} \le B_r + B_s \implies B_m \le m B_1.$$
2. **Equality realizes the excluded cube $Q_\ell$!** Suppose $B_1 = 1$ and $B_m = m$. Then *every* quadrilateral must hit equality! Recall from Chapter 1.4 that equality in the quadrilateral inequality forces opposite sides to have equal length. Using elementary column operations over $\mathbb{F}_2$, you can transport any pair of subspaces with sum-dimension $m + r$ to any other such pair while keeping its distance fixed $\implies d(x_U, x_V)^2 = r$ for **every** pair at Grassmannian distance $r$! Picking $\ell = k + 1$ disjoint pairs of basis columns (possible since $\ell < m$) produces $2^\ell$ subspaces whose squared distances are exact Hamming distances—an **isometric copy of the excluded cube $Q_{k+1}$**!
3. **Compactness $\implies$ Uniform strict gap:** By taking a rescaled ultralimit if the gap vanished, there must exist a uniform constant $\eta > 0$ (independent of $X$ and the map!) such that:
   $$B_m \le (m - \eta) B_1!$$

### Step 2: Sparse Matrices on Rapidly Growing Sets
Choose $\varepsilon > 0$ small enough that $\alpha = (m - \eta)(1 + \varepsilon) < m$. Iterating the Grassmannian fiber construction ($j$ rounds, starting from the complete graph on $D$ vertices) builds a symmetric stochastic matrix on $N_j = D^{m^j}$ vertices with:
- Row support (degree) at most $C_j D$, and
- Nonlinear Poincaré constant at most $C' \alpha^j$!

Look at the crucial win: the vertex count grows like $D^{m^j}$ (exponent $m^j$), while the Poincaré constant grows only like $\alpha^j$ with **$\alpha < m$**!

### Step 3: Balanced Replacement Product $\to$ Fixed Degree!
Finally, apply the **Reingold–Vadhan–Wigderson balanced replacement product** (taking a large base graph from Step 2 and replacing each vertex with a small cloud, alternating steps inside the cloud and deterministic matching steps across clouds) together with Mendel–Naor's **Cesàro lazy-walk estimate** in Hadamard spaces. Because the Step 2 Poincaré constant grows strictly slower than $m^j$, iterating the replacement product locks the degree down to a **single fixed constant** while keeping the Poincaré bound uniformly $\le \gamma$ across graphs of arbitrarily large size! $\blacksquare$

---

## Exercises

1. **Connectivity check:** Suppose a graph $G$ is disconnected (two nonempty components $A, B$ with no edges between them). Place all vertices of $A$ at $0 \in \mathbb{R}$ and all vertices of $B$ at $1 \in \mathbb{R}$. Compute $\mathcal{E}_G(x)$ and $\mathcal{V}(x)$ to confirm that every port graph must be connected!
2. **Grassmannian distances:** For $W = \mathbb{F}_2^4$ ($m = 2$), check that if $U = \operatorname{span}(e_1, e_2)$ and $V = \operatorname{span}(e_1, e_3)$, then $\dim(U + V) = 3 = m + 1$ (adjacent, $r = 1$), whereas if $V' = \operatorname{span}(e_3, e_4)$, then $\dim(U + V') = 4 = m + 2$ (complementary, $r = 2$).
