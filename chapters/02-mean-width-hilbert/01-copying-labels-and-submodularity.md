# Chapter 2.1: Copying a Common Label & Submodularity

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `ew.tex` (§1 & start of §2)  
> **Prerequisites:** [Chapter 1.4](../01-spectral-geometry/04-crossing-wires-and-cat0.md)  
> **Next:** [Chapter 2.2: The Mean-Width Law](02-the-mean-width-law.md)

---

## Learning Goals
- Understand **homogenization** of prices on a spectral flat (translation-invariant, jointly convex, positively homogeneous).
- Master the **Copying Inequality (`lem:submod`)**: appending a copy of an already-shared label to a new site $z$ costs at most $(\delta(I \cup \{z\}) - \delta(I))\log_2 q$.
- Deduce **submodularity** of $\delta$ on intersecting sets and the **half-perimeter upper bound** on a triangle via Behrend's 3-AP-free set!

---

## 1. Homogenizing Prices on a Spectral Flat
- *[PSEUDO-TEXT]* Prove Lemma (`lem:homogenization`): on a spectral flat $\mathbb{R}^D$, $H(T; x)$ is jointly convex and bounded along translations $\implies$ translation-invariant; $H(T; tx)/t$ is nondecreasing and bounded $\implies$ taking $t \to \infty$ gives a positively homogeneous price system with the exact same Euclidean wire distances!

## 2. The Incremental Cost of Copying a Common Label
- *[PSEUDO-TEXT]* Suppose $T$ already carries a shared $q$-valued label $h$ on sites $I$, and we want to append a copy $g = h$ at a new site $z \notin I$.
- **Proposition (Copying a Common Label):** $H(T') \le H(T) + (\delta(I\cup\{z\}) - \delta(I))\log_2 q$.
- *Guided walkthrough of the algebraic trick:*
  1. Start with $T \otimes \Delta_{I\cup\{z\}}(L)$ with $L = 2r(q-1)+1$.
  2. Use polynomial interpolation (evaluating a degree-$2r(q-1)$ monomial product at $L$ points selected by the shared label) to enforce $g = h + \sum_{j=2}^r v_j - (r-1)v_1$.
  3. Apply two **quadratic-weight degenerations** (powers of $\epsilon \to 0$ + Zariski closure!): first weight $(g-h)^2$ forces $g = h$; second weight $\sum(v_j - v_1)^2$ forces all $v_j$ equal, producing $T' \otimes \Delta_I(q)$!
  4. Apply to $T^{\otimes m}$ and divide by $m$ as $m \to \infty$ so $\frac{1}{m}\log_2(2r(q^m-1)+1) \to \log_2 q$!
- **Corollary:** $\delta$ is **submodular** on intersecting sets: $\delta(A\cup B) + \delta(A\cap B) \le \delta(A) + \delta(B)$ whenever $A \cap B \ne \emptyset$.

## 3. Behrend's Trick: The Triangle Half-Perimeter Bound
- *[PSEUDO-TEXT]* Use three wires of dimension $n$ around a triangle $\{a,b,z\}$ and a Behrend 3-AP-free set $B \subset [\lfloor n/3 \rfloor]$ of size $n^{1-o(1)}$ to extract a diagonal of size $\lfloor n/3 \rfloor |B| = n^{2-o(1)}$.
- Taking prices and dividing by $\log_2 n$ gives:
  $$2\delta(\{a,b,z\}) \le d(a,b) + d(b,z) + d(z,a) \implies \delta(\{a,b,z\}) \le \tfrac{1}{2}\operatorname{per}(\triangle abz)!$$
- **[PLANNED FIGURE `fig_2_1_behrend_triangle.png`]:** Diagram of the triangle of three $n$-wires and the 3-AP-free restriction $j-i \in B$, $k-j \in B$, $k-i \in 2B$ forcing $j-i = k-j$.

## 4. Exercises (Planned)
1. Verify algebraically that on the support $g = h + \sum_{j=2}^r v_j - (r-1)v_1$, $(g-h)^2$ splits as a sum of local integer weights at sites $1, \dots, r, z$.
2. Show that if $z$ lies on the line segment $[a,b]$, the triangle bound forces $\delta(\{a,b,z\}) = d(a,b)$ (copying onto a segment is free!).
