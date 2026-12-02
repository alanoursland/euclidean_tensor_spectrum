# Chapter 1.1: The Calculus of Spectral Prices

> **Status:** `Draft`  
> **Source:** `prices.tex` (§1)  
> **Prerequisites:** [Chapter 0.2](../00-foundations/02-strassens-asymptotic-spectrum.md), [Appendix B](../../appendices/B-discrete-math-asymptotics.md), [Appendix E.2](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 1.2: Strassen's Comparison & Geodesic Extension](02-strassen-comparison-and-geodesics.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- Derive a **pseudometric** $d(a, b) = H(E_{ab}(2))$ from any Strassen spectral point.
- Prove the **spanning-tree bound**, **index transport (Lipschitz) bound**, **subset normalization**, and **ordinary-sum bound**.
- Understand and prove the **Zariski Closure Lemma** (`lem:spectral-closure`) and why limits of spectral spaces remain spectral spaces.

---

## 1. Wire Distances Form a Pseudometric

Fix a field $k$, a finite set of sites $J$ ($|J| \ge 2$), and a spectral point $F$ on $J$, with price $H(T) = \log_2 F(T)$. For any nonempty subset $S \subseteq J$ and any pair $a, b \in J$, define:
$$\delta(S) = H\bigl(\Delta_S(2)\bigr), \qquad d(a, b) = H\bigl(E_{ab}(2)\bigr).$$

First, how does a $q$-valued shared label $\Delta_S(q)$ scale with $q$? Because $\Delta_S(q)^{\otimes m} \cong \Delta_S(q^m)$ and restriction can shrink any dimension to any smaller integer, sandwiching $q^m$ between consecutive powers of $2$ ($2^{\lfloor m \log_2 q \rfloor} \le q^m \le 2^{\lceil m \log_2 q \rceil}$), taking $\log_2 F$, and dividing by $m \to \infty$ gives the exact scaling law:
$$H\bigl(\Delta_S(q)\bigr) = \delta(S) \log_2 q, \qquad H\bigl(E_{ab}(q)\bigr) = d(a, b) \log_2 q.$$

Now watch **geometry emerge directly from tensor algebra**:

1. **Pseudometric ($d$ obeys the triangle inequality):**
   - $d(a, a) = 0$ (both ends of the wire sit at $a$, giving a nonzero local vector equivalent to $1$).
   - $d(a, b) = d(b, a) \ge 0$ (symmetry and $F \ge 1$ on nonzero tensors).
   - **Triangle inequality:** Contracting $E_{ab}(2) \otimes E_{bc}(2)$ at the common site $b$ produces $E_{ac}(2)$ by a local linear map at $b$. By monotonicity and additivity:
     $$d(a, c) \le d(a, b) + d(b, c).$$

2. **Spanning-Tree Bound:**
   For any nonempty subset $S \subseteq J$, discarding all legs outside $\{a, b\} \subseteq S$ restricts $\Delta_S(2)$ to $E_{ab}(2)$. Conversely, given *any* spanning tree joining the sites of $S$ (possibly using auxiliary vertices), start with the tensor product of binary wires along the tree edges; at each vertex, apply the local map that equates all incident wire labels (and keeps one copy if the vertex is in $S$). That restriction produces $\Delta_S(2)$! Hence:
   $$\operatorname{diam}(S) \le \delta(S) \le \sum_{ab \text{ in tree}} d(a, b).$$

3. **Index Transport (Lipschitz) Bound:**
   Let $x = (x_1, \dots, x_r)$ and $y = (y_1, \dots, y_r)$ be two placements of the same nonzero tensor $T$ (whose $i$-th index has dimension $q_i$). To move the $i$-th index from $x_i$ to $y_i$, supply a wire $E_{x_i y_i}(q_i)$ and contract at $x_i$ (as in Figure 1 of Chapter 0.1). Doing this for all $r$ indices—and symmetrically in reverse—yields:
   $$\bigl|H(T; x) - H(T; y)\bigr| \le \sum_{i=1}^r d(x_i, y_i) \log_2 q_i.$$
   In particular, moving an index across distance $0$ never changes $H(T; x)$, so sites at distance $0$ can always be identified (forming a genuine metric quotient!).

---

## 2. Spectral Spaces & Subset Normalization

We want prices to live not just on one finite set $J$, but consistently across an entire metric space (eventually $\mathbb{R}^d$ or a Hilbert space $K$).

> **Definition (Spectral Space):**  
> A **spectral space** is a metric space $(X, d)$ equipped with prices $H(T; x)$ for all finite placements of tensors over $k$ such that:
> - Inserting trivial $1$-dimensional slots leaves prices unchanged, $H(0) = -\infty$, and nonzero tensors at a single site have price $0$.
> - Every binary wire $E_{uv}(2)$ has price equal to its metric distance $d(u, v)$.
> - On every finite subset $S \subset X$ of positive diameter, all prices on $S$ have the form
>   $$H(T; x) = \delta(S) \log_2 F_S(T)$$
>   for a **single** spectral point $F_S$ on $S$ (where $\delta(S) = H(\Delta_S(2)) > 0$).

Wait: if we start with a *single* spectral point $F$ on a big finite set $J$ and restrict our attention to a smaller subset $S \subset J$ (adjoining trivial $1$-dimensional slots outside $S$), does it automatically give a spectral point $F_S$ on $S$?

**YES! — Subset Normalization:**  
Let $G(T) = F(\text{extend } T \text{ to } J)$ and let $e = \delta(S) > 0$. We claim $G^{1/e}$ is a spectral point on $S$!
- Monotonicity, normalization, and multiplicativity are immediate.
- **Why does additivity need proof?** Because a direct sum $U \oplus_S V$ separates blocks only on $S$, whereas $F$ is additive for direct sums $\oplus_J$ that separate blocks on *all* of $J$!
- **The binomial-block trick:** Expand $(U \oplus_S V)^{\otimes n}$ and group terms by the number $j \in \{0, \dots, n\}$ of $U$-factors. After local basis changes on $S$, the $j$-th block is
  $$B_j = U^{\otimes j} \otimes V^{\otimes (n-j)} \otimes \Delta_S\!\left(\binom{n}{j}\right).$$
  Each block $B_j$ is a restriction of $(U \oplus_S V)^{\otimes n}$, and conversely $(U \oplus_S V)^{\otimes n}$ is the *ordinary sum* of the $n+1$ blocks $B_0, \dots, B_n$ (which is a restriction of their direct sum on $J$!). Therefore:
  $$\max_{0 \le j \le n} G(B_j) \le G(U \oplus_S V)^n \le (n+1) \max_{0 \le j \le n} G(B_j).$$
  Notice that $G(B_j)^{1/e} = \binom{n}{j} G(U)^{j/e} G(V)^{(n-j)/e}$—which are **literally the terms of the binomial expansion of $(G(U)^{1/e} + G(V)^{1/e})^n$**! Taking $1/(en)$-th powers and letting $n \to \infty$ kills $(n+1)^{1/(en)} \to 1$, proving
  $$G(U \oplus_S V)^{1/e} = G(U)^{1/e} + G(V)^{1/e}!$$

---

## 3. Ordinary Sums & The Zariski Closure Lemma

Because an ordinary sum $\sum_i T_i$ on output sites $S$ is a restriction of a direct sum on $S$ (even if each $T_i$ was built using completely different auxiliary sites outside $S$!), the normalized spectral point $F_S$ immediately gives the **ordinary-sum bound**:
$$H\!\left(\sum_i T_i\right) \le \delta(S)\log_2 \sum_i 2^{H(T_i)/\delta(S)} \le \max_i H(T_i) + \delta(S)\log_2 \#\{i\}.$$

This gives a remarkably short proof of one of the most useful lemmas in algebraic complexity (**border-rank / degeneration closure**):

> **Lemma 1.1 (Zariski Closure at a Fixed Placement):**  
> In a fixed finite tensor format (ambient dimension $D$), if $H(U; x) \le B$ for every nonzero $U$ in a set $\mathcal{A}$, then $H(T; x) \le B$ for every nonzero $T$ in the **Zariski closure** of $\mathcal{A}$ (the zero set of all polynomials vanishing on $\mathcal{A}$).

**Proof (5 lines!):**
For any $n \ge 1$, the map $U \mapsto U^{\otimes n}$ is a homogeneous degree-$n$ polynomial map in the $D$ coordinates of $U$. Its image on $\mathcal{A}$ therefore spans a subspace of dimension at most the number of degree-$n$ monomials in $D$ variables:
$$M(n) = \binom{n + D - 1}{D - 1} \le (n+1)^D.$$
Because every linear equation vanishing on $\{U^{\otimes n} : U \in \mathcal{A}\}$ is a polynomial equation vanishing on $\mathcal{A}$, it must also vanish on $T^{\otimes n}$ for any $T$ in the Zariski closure! Thus $T^{\otimes n}$ is an ordinary linear combination of at most $M(n)$ powers $U_i^{\otimes n}$ from $\mathcal{A}$. Applying the ordinary-sum bound at placement $x$ gives:
$$n H(T; x) = H(T^{\otimes n}; x) \le n B + \delta(S)\log_2 M(n).$$
Divide by $n$ and let $n \to \infty$: $\frac{\log_2 M(n)}{n} \to 0$, so $H(T; x) \le B$! $\blacksquare$

*(In Chapter 2.1, this lemma lets us take polynomial degenerations $\epsilon \to 0$ with Laurent maps without losing our price bounds!)*

---

## 4. Limits of Spectral Spaces

Finally, two limiting operations preserve the entire spectral-space structure:
1. **Metric completion:** By the Lipschitz transport bound, for any fixed tensor $T$, $H(T; x)$ is uniformly continuous in the placement $x$, so it extends uniquely to the metric completion $\overline{X}$.
2. **Pointed metric ultralimits** (see [Appendix E.3](../../appendices/E-math-toolboxes.md#e3-metric-geometry-ultralimits--cat0-spaces)): Given a sequence of spectral spaces (possibly rescaled by constants $\lambda_n > 0$), for any fixed tensor $T$ placed at bounded distance from the basepoints, the prices $H_n(T; x^{(n)})$ stay bounded (by the transport bound), and on any finite limit set $S$ of positive diameter the scales $\delta_n(S)$ are bounded above and away from $0$ (by the spanning-tree bound). Passing to the ultralimit preserves every spectral-point axiom!

---

## Exercises

1. **Cut-rank pseudometric:** For the flattening-rank spectral point across a cut $A \mid B$ of $J$, compute $d(a, b)$ for all pairs $a, b \in J$, and compute $\delta(S)$ for any subset $S \subseteq J$.
2. **Spanning tree:** Explicitly write out the local linear map at a degree-$3$ vertex of a spanning tree that equates three incident binary wire labels and keeps one output copy.
3. **Why $T^{\otimes n}$ is essential:** Give a simple example of a set $\mathcal{A}$ of $2 \times 2$ matrices with $\operatorname{rank}(U) \le 1$ whose linear span contains rank-$2$ matrices, and explain why the Zariski closure lemma *does* still hold for $\mathcal{A}$ (it's already Zariski-closed!) while its linear span is not.
