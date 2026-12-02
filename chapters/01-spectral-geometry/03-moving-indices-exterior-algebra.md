# Chapter 1.3: Moving Indices with Exterior Algebra

> **Status:** `Draft`  
> **Source:** `prices.tex` (§2.2 & §2.3)  
> **Prerequisites:** [Chapter 1.2](02-strassen-comparison-and-geodesics.md), [Appendix B.3](../../appendices/B-discrete-math-asymptotics.md), [Appendix C.1](../../appendices/C-probability-and-gaussians.md), [Appendix E.1](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 1.4: Crossing Wires Force Euclidean Geometry](04-crossing-wires-and-cat0.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- Use the exterior-algebra identity $D_j L_i + L_i D_j = \delta_{ij} I$ to prove **single-index log-convexity** along a geodesic (`lem:wire-one-index`).
- Upgrade single-index convexity to **Joint Convexity of Placement** (`prop:joint-convexity`) under *any* coupling $\mu$ with the prescribed marginals.
- Deduce **Busemann convexity** and embed every spectral space into a **complete, uniquely geodesic spectral space** (`cor:spectral-geodesic`).

---

## 1. The Exterior-Algebra Trick: Moving One Index

Suppose $A, C, B$ are three sites with $C$ sitting at fraction $u \in [0, 1]$ along the interval from $A$ to $B$:
$$d(A, C) = u\, d(A, B), \qquad d(C, B) = (1 - u)\, d(A, B).$$
Let $T$ be any nonzero tensor with a marked index of dimension $q \ge 2$, and write $T_A, T_C, T_B$ for the same coefficient array with that marked index placed at $A, C$, or $B$ (and all other indices fixed).

By the index-transport bound (Chapter 1.1), $F(T_A) \le q^{d(A, B)} F(T_B)$ and $F(T_B) \le q^{d(A, B)} F(T_A)$. Now we ask: **is $H(T_C)$ convex along the geodesic $A \to C \to B$?**

> **Lemma 1.4 (One-Index Log-Convexity — `lem:wire-one-index`):**  
> For every $0 \le u \le 1$ and every nonzero tensor $T$ with a marked index,
> $$F(T_C) \le F(T_A)^{1-u} F(T_B)^u \qquad \Longleftrightarrow \qquad H(T_C) \le (1-u) H(T_A) + u H(T_B).$$

### The Proof (Pure Magic from [Toolbox E.1](../../appendices/E-math-toolboxes.md#e1-exterior-algebra--the-anticommutation-identity))
Take the $n$-th tensor power $T^{\otimes n}$, so the marked index now has huge dimension $Q = q^n$. On the exterior degree-$b$ space $\bigwedge^b k^Q$ (dimension $R = \binom{Q}{b}$), creation $L_i$ and contraction $D_j$ satisfy the integer identity:
$$D_j L_i + L_i D_j = \delta_{ij} I \qquad \text{(over }\mathbb{Z}\text{, hence over every field }k\text{!)}.$$

Contract this identity against the old marked index $j$ of $T^{\otimes n}$, leaving the fresh index $i$ at site $C$, the input exterior index $\alpha \in \bigwedge^b k^Q$ at site $A$, and the output exterior index $\beta \in \bigwedge^b k^Q$ at site $B$. Because $\delta_{ij} I_{\beta \alpha}$ equates $i = j$ and $\alpha = \beta$, the **sum** of the two terms is literally:
$$\text{Term 1} + \text{Term 2} = T_C^{\otimes n} \otimes E_{AB}(R)!$$

Now look at how each term is built locally across $A - C - B$:

![Two-path exterior implementation of D_j L_i + L_i D_j = delta_{ij} I](../../figures/fig_1_3_exterior_two_paths.png)

- **Term 1 ($D_j L_i$):** Send $\alpha$ from $A \to C$ along an $R$-wire; apply $L_i$ at $C$ (bumping exterior degree $b \to b+1$, exposing the new index $i$ at $C$); send the result from $C \to B$ along an $R_+$-wire ($R_+ = \binom{Q}{b+1}$); contract with $D_j$ and $T_B^{\otimes n}$ at $B$!
- **Term 2 ($L_i D_j$):** Contract $T_A^{\otimes n}$ with $D_j$ at $A$ (dropping degree $b \to b-1$); send from $A \to C$ along an $R_-$-wire ($R_- = \binom{Q}{b-1}$); apply $L_i$ at $C$ (exposing $i$); send from $C \to B$ along an $R$-wire!

Now evaluate $F$! Using $t = d(A, B)$, $d(A, C) = ut$, $d(C, B) = (1-u)t$, and dividing both sides by $F(E_{AB}(R)) = R^t = R^{ut} R^{(1-u)t}$, the $R$-wires **cancel completely**, leaving:
$$F(T_C)^n \le F(T_B)^n \left(\frac{R_+}{R}\right)^{(1-u)t} + F(T_A)^n \left(\frac{R_-}{R}\right)^{ut}!$$

Set the slope $s = \frac{1}{t}\log_q\!\bigl(F(T_A)/F(T_B)\bigr) \in [-1, 1]$ (guaranteed to lie in $[-1, 1]$ by the index-transport bound!). By our binomial ratio trick ([Appendix B.3](../../appendices/B-discrete-math-asymptotics.md#b3-binomial-coefficients--two-counting-bounds)), choose $b$ so that $R_\pm / R = Q^{\pm s + o(1)} = q^{\pm n s + o(n)}$. Taking $n$-th roots as $n \to \infty$, **both** terms converge to the exact same value:
$$F(T_B) q^{(1-u)ts} = F(T_A) q^{-uts} = F(T_A)^{1-u} F(T_B)^u! \qquad \blacksquare$$

---

## 2. Moving Several Indices Together: Joint Convexity

What happens when we move **several** indices simultaneously along geodesics—say, moving *both* ends of a binary wire $E_{ab}(2)$ from $(a, a)$ to $(b, b)$?
- At fraction $t$ of the journey, both ends sit at the same point $[a, b]_t$, so the true price is **$0$**!
- If we apply Lemma 1.4 one index at a time, we get the average over **independent** endpoint choices $(x_1, x_2) \in \{a, b\}^2$:
  $$(1-t)^2 \cdot 0 + t^2 \cdot 0 + 2t(1-t)\, d(a, b) = 2t(1-t)\, d(a, b) > 0.$$
  That misses the sharp bound $0$!
- To get $0$, we need **synchronized** endpoint choices ($x_1 = x_2$, choosing $(a, a)$ with probability $1-t$ and $(b, b)$ with probability $t$)!

Amazingly, *any* joint probability distribution $\mu$ with the right marginals works for *every* tensor!

> **Proposition 1.5 (Joint Convexity of Placement — `prop:joint-convexity`):**  
> For each marked index $i$, let $z_i = [a_i, b_i]_{t_i}$ lie at fraction $t_i \in [0, 1]$ from $a_i$ to $b_i$. For **any** joint probability law $\mu$ on endpoint choices $x = (x_1, \dots, x_r)$ that puts $x_i = b_i$ with marginal probability $t_i$ and $x_i = a_i$ otherwise:
> $$H(T; z) \le \mathbb{E}_\mu\bigl[H(T; x)\bigr].$$

### Proof Intuition: The Binary-Splitting Table Game
Why can we replace independent endpoint choices by an *arbitrary* coupling $\mu$? Remember [Appendix C.1](../../appendices/C-probability-and-gaussians.md#c1-expectation-variance-and-chebyshevs-inequality): an **additive function** $g(x) = c_0 + \sum_i f_i(x_i)$ has the **exact same expectation** under *every* coupling $\mu$ with the same marginals!

So the strategy is to split $T^{\otimes n}$ into a bounded-depth binary tree of tensors whose normalized endpoint price tables $N(x)$ become $\varepsilon$-close to additive functions!
1. Start at the root with $T^{\otimes n}$ and upper-bound table $N(x) = H(T; x)$ for $x \in \prod_i \{a_i, b_i\}$.
2. Pick a marked index $i$ (dimension $Q = q^n$, endpoints $a, b$ at distance $d$). Adjoin an $ab$-wire of dimension $R = \binom{Q}{l}$ and split $T^{\otimes n} \otimes E_{ab}(R)$ into two children using $D_j L_i + L_i D_j = \delta_{ij} I$!
3. Writing $N_0, N_1$ for the table slices at $a, b$, choosing level $l$ so $(d/n)\log_2(R_\pm / R) = \pm c + o(1)$ gives the two children improved upper-bound tables (after subtracting the adjoined wire):
   $$\bigl(\min\{N_0, N_1 + c\},\; N_1\bigr) \qquad \text{and} \qquad \bigl(N_0,\; \min\{N_1, N_0 - c\}\bigr).$$
4. Look at the difference $D = N_0 - N_1$: in the two children, the new differences are $\min(D, c)$ and $\max(D, c)$! Picking $c$ at the **midpoint** of the range of $D$ **cuts the variation of $N_0 - N_1$ in half**—without increasing the variation along any other coordinate!
5. After finitely many rounds (fixed depth for fixed $\varepsilon > 0$), every coordinate difference at every leaf varies by at most $\varepsilon$, so each leaf table lies within $r\varepsilon$ of an additive function $c_0 + \sum_i f_i(x_i)$!
6. Apply independent relocation (iterated Lemma 1.4) at each leaf, swap the product-law expectation for the $\mu$-expectation (error $\le 2r\varepsilon$), sum back up the tree (costing $\le 1/n$ per level), and let $n \to \infty$ then $\varepsilon \downarrow 0$! $\blacksquare$

---

## 3. Geodesic Extension & Busemann Convexity

Apply Proposition 1.5 to a single binary wire $E(2)$ moving both ends synchronously ($t_1 = t_2 = t$, coupled so both pick $(a, c)$ with probability $1-t$ and $(b, e)$ with probability $t$). Instantly we get **Busemann convexity**:
$$d\bigl([a, b]_t,\, [c, e]_t\bigr) \le (1 - t)\, d(a, c) + t\, d(b, e) \qquad (0 \le t \le 1).$$

Look at what follows in three lines:
1. **Uniqueness of interval points:** Setting $c = a, e = b$ gives $d([a, b]_t, [a, b]'_t) \le 0$, so every interval point $[a, b]_t$ is **unique**!
2. **Complete geodesic embedding (`cor:spectral-geodesic`):** Starting from *any* spectral space, repeatedly insert midpoints for all pairs (Theorem 1.3) in countably many rounds and take the metric completion (Chapter 1.1). Every spectral space embeds (with all prices unchanged!) into a **complete, uniquely geodesic spectral space** in which **every tensor price $H(T; x)$ is jointly convex along simultaneous geodesics**!

---

## Exercises

1. **Concrete CAR check:** On $\bigwedge^1 k^3$ (basis $e_1, e_2, e_3$), compute $(D_j L_i + L_i D_j)(e_1)$ explicitly for $(i, j) = (1, 1)$ and $(i, j) = (2, 1)$ and verify you get $e_1$ and $0$.
2. **Verify the child differences:** If $D = N_0 - N_1$, verify algebraically that $\min(N_0, N_1 + c) - N_1 = \min(D, c)$ and $N_0 - \min(N_1, N_0 - c) = \max(D, c)$.
3. **Why synchronized coupling beats independent coupling:** For a binary wire moving from $(a, c)$ to $(b, e)$ with $a = c$ and $b = e$, compare the independent bound vs. the synchronized bound at $t = 1/2$.
