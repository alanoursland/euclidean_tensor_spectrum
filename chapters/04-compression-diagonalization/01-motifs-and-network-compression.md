# Chapter 4.1: Motifs and Wire-Network Compression

> **Status:** `Draft`  
> **Source:** `compressor.tex` (& `compressor-appendix.tex`)  
> **Prerequisites:** [Chapter 1.4 (CAT(0) Curvature)](../01-spectral-geometry/04-crossing-wires-and-cat0.md), [Chapter 3.2 (Port Graphs)](../03-cube-exclusion-routing/02-port-graphs-nonlinear-expanders.md)  
> **Next:** [Chapter 4.2: Exact Descent with Tagged-Permutation Gates](02-exact-descent-with-tag-gates.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- State **Theorem 4.1 (`thm:conversion`)**: how *any* quadratic metric inequality over all spectral points automatically compiles into an **exact** ordinary-sum wire-replacement identity with quadratic width energy bound.
- Follow the **6-party CAT(0) motif (`lem:motif`)** achieving factor $31/16 < 2$, so choosing the cheaper of two contracted layouts strictly shrinks wire energy ($H'/2 < 1$)!
- See how alternating 6-party motif shrinking with **port-graph degree refresh** compresses surviving wire width exponentially by $2^{-T}$ (`thm:compressor`).

---

## 1. Compiling Metric Inequalities into Exact Wire Identities (`thm:conversion`)

Fix a finite set of parties, a multiset $D$ of **demand** edges (with positive rational masses $p_e$), and a connected spanning multigraph $S$ of **supply** edges (with masses $q_e$). For integer wire widths $b = (b_e)_{e \in D}$ and $c = (c_e)_{e \in S}$, define the dual quadratic width energies:
$$\|b\|_p^2 = \sum_{e \in D} \frac{b_e^2}{p_e}, \qquad \|c\|_q^2 = \sum_{e \in S} \frac{c_e^2}{q_e}.$$

> **Theorem 4.1 (Conversion of a Fixed Motif — `thm:conversion`):**  
> Suppose that for **every** spectral point on these parties over $F$,
> $$\sum_{e \in D} p_e d_e^2 \le H \sum_{e \in S} q_e d_e^2.$$
> Then for every $H' > H$ and all demand widths $b$, there is an **exact** ordinary-sum identity
> $$W_D(b) = \sum_\alpha \left(\bigotimes_v L_{v, \alpha}\right) W_S(c_\alpha), \qquad \|c_\alpha\|_q^2 \le H' \|b\|_p^2 + O(1),$$
> where $W_D(b) = \prod_{e\in D} E_e(2^{b_e})$, each index $\alpha$ consists of $O(1)$ integers of size $O(\max b_e + 1)$, and every local map entry $L_{v, \alpha}$ is explicitly computable in polynomial time!

### Proof Idea (Cauchy–Schwarz + Strassen Comparison!)
1. Pick $R \in (\sqrt{H}, \sqrt{H'})$. Round $b / \|b\|_p$ up to a finite rational grid $z$ with $\|z\|_p \le 1 + \epsilon$. By weighted Cauchy–Schwarz and the metric inequality:
   $$\sum_{e \in D} z_e d_e < R \left(\sum_{e \in S} q_e d_e^2\right)^{1/2} = \max_{w \ge 0,\; \|w\|_q \le R} \sum_{e \in S} w_e d_e.$$
2. Compactness of the spectrum + **Strassen's Strict Spectral Comparison** (Chapter 1.2) yields a fixed base identity replacing $W_D(hBz)$ by an ordinary sum of supply products with $\|w\|_q \le hBR$ and selector length $s$ satisfying $s/(hB) \ll 1$.
3. For arbitrary $b$, take $u = \lceil \|b\|_p / (hB) \rceil$ copies of the base identity and **group** all $u$-tuples of base selectors by their **total** supply payload vector $v = (v_e)_{e \in S}$, broadcasting the $us$ selector bits along every connected supply edge! This keeps the outer sum index $\alpha = v$ tiny while maintaining $\|c_\alpha\|_q^2 \le H' \|b\|_p^2 + O(1)$! $\blacksquare$

---

## 2. The 6-Party Energy-Saving Motif (`lem:motif`)

Where do we get a metric inequality that **strictly shrinks** wire energy? From a six-party graph $\{A, B, C, D, M, N\}$ with demands $AB$ (mass $r = 1/3$) and $CD$ (mass $1$), and two symmetric supply groups:
$$G_1 = \{AC, AM, CM, DN\}, \qquad G_2 = \{BC, BN, CN, DM\}.$$

![Six-party supply graph and its two contracted layouts](../../figures/fig_4_1_six_party_motif.png)

> **Lemma 4.2 (Six-Party Energy Saving — `lem:motif`):**  
> There exist positive rational supply masses $q_e$ (summing to $1 + r = 4/3$ in each group $G_1, G_2$) such that in **every CAT(0) space** (hence every spectral wire pseudometric over $F$!):
> $$\frac{1}{3} d_{AB}^2 + d_{CD}^2 \le \frac{31}{16} \sum_{e \in G_1 \cup G_2} q_e d_e^2.$$

### Proof (4 Lines of Pure CAT(0) Geometry!)
Let $E$ be the weighted sum of squared lengths with effective coefficients $\frac{1}{2}$ on $(AC, BC)$, $\frac{1}{4}$ on $(AM, BN)$, $\frac{5}{6}$ on $(CM, CN)$, and $1$ on $(DM, DN)$ (total per group $= \frac{31}{12}$).
1. Put $U = [C, M]_{1/3}$ and $V = [C, N]_{1/3}$. The CAT(0) inequality (Chapter 1.4) gives $\frac{1}{2}AC^2 + \frac{1}{4}AM^2 \ge \frac{3}{4}AU^2 + \frac{1}{6}CM^2$ (and symmetrically for $B, N, V$).
2. At the midpoint $O$ of $MN$, the squared midpoint inequality gives $CM^2 + CN^2 + DM^2 + DN^2 \ge 2CO^2 + 2DO^2 + MN^2 \ge CD^2 + MN^2$.
3. By Busemann convexity, $UV \le MN/3$, so $AB \le AU + BV + MN/3$. Weighted Cauchy–Schwarz gives $\frac{1}{3}AB^2 \le \frac{25}{27}(\frac{3}{4}(AU^2 + BV^2) + MN^2)$!
4. Adding (1)–(3) yields $E \ge \frac{1}{3}AB^2 + CD^2$. Dividing by $\frac{31}{16}$ normalizes the group masses to $4/3$! $\blacksquare$

### Why $\frac{31}{16} < 2$ Gives a Strict Contraction!
Pick $H' \in (\frac{31}{16}, 2)$ in Theorem 4.1. Now look at the two layouts in Figure 1:
- **Layout 1** merges $ACM$ together and $DN$ together—making every wire in $G_1$ **local (cost $0$)** and retaining only $G_2$!
- **Layout 2** merges $BCN$ together and $DM$ together—making every wire in $G_2$ **local (cost $0$)** and retaining only $G_1$!

Because the surviving energies under Layout 1 and Layout 2 sum to the total supply energy $\le H' \|b\|_p^2$, **the cheaper of the two layouts retains at most $\frac{H'}{2} < 1$ of the demand energy!**

---

## 3. Iterated Wire Compression (`thm:compressor`)

To compress an entire bounded-degree wire network (degree $d_0$) by an exponential factor $2^{-T}$ over $T$ blocks:
1. **Shrink:** Pair up thick/thin edges across a collection of 6-party motifs, apply Theorem 4.1, and pick the cheaper of the two global layouts (Layout 1 vs. Layout 2) so surviving wire energy drops by a fixed factor $< 1$!
2. **Refresh degree via Port Graphs:** Merging vertices in Layout 1 or 2 increases vertex degree. Whenever a vertex collects too many incident ports, apply Theorem 4.1 a second time—now using the **nonlinear Poincaré inequality $\mathcal{V}(x) \le \gamma \mathcal{E}_G(x)$** of a bounded-degree **port graph** $G$ (Chapter 3.2)! That restores degree $d_0$ at a bounded energy cost.
3. **Iterate:** Balancing enough shrinking substeps per degree-refresh block gives **Theorem `thm:compressor`**: an exact expansion of the network into a sum of terms where the total surviving internal wire width in every term is at most **$2^{-T}$** times the initial energy scale!

---

## Exercises

1. **Check the magic fraction $31/16$:** Sum the effective coefficients $\frac{1}{2} + \frac{1}{4} + \frac{5}{6} + 1$ in Lemma 4.2 and verify you get $\frac{31}{12}$. Divide by $\frac{4}{3}$ and confirm the ratio is $\frac{31}{16} = 1.9375 < 2$!
2. **Weighted Cauchy–Schwarz step:** Verify that for any nonnegative reals $x, y, z$, $(x + y + z/3)^2 \le \frac{25}{9}(\frac{3}{4}x^2 + \frac{3}{4}y^2 + z^2)$ (hint: rewrite $x + y + z/3 = \frac{2}{\sqrt{3}}(\frac{\sqrt{3}}{2}x) + \frac{2}{\sqrt{3}}(\frac{\sqrt{3}}{2}y) + \frac{1}{3}(z)$ and compute $\frac{4}{3} + \frac{4}{3} + \frac{1}{9} = \frac{25}{9}$!).
