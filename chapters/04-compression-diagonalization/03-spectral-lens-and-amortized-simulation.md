# Chapter 4.3: The Spectral Lens & Amortized Simulation

> **Status:** `Draft`  
> **Source:** `descent.tex`  
> **Prerequisites:** [Chapter 4.2](02-exact-descent-with-tag-gates.md), [Chapter 3.5](../03-cube-exclusion-routing/05-almost-linear-tagged-permutations.md)  
> **Next:** [Chapter 4.4: The Diagonal Contradiction](04-the-diagonal-contradiction.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- See **why** naively iterating `prop:oracle-descent` + `thm:cheaptag` gets stuck (new open catalyst ports blow up the boundary term $e$!).
- Master the **Spectral Lens Lemma (`lem:lens`)** and **Grid Reuse (`lem:reuse`)**: splicing catalyst wires along coordinate rails across a $k$-dimensional grid $\{3, 6, \dots, 3g\}^k$ to far-away foci $\pm R e_j$ cuts open catalyst ports per copy by $g$ while losing only $O_k(E g^2/R)$ in excess wire length!
- Prove **Theorem 4.6 (`thm:collapse` — Amortized Simulation)**: for *any* fixed $A$, a batch of $q = V^{o(1)}$ copies of a size-$V$ computation ("tick") with $\le V/w^{A'}$ pins can be catalytically approximated in size **$\le q V / w^A$**!

---

## 1. The Boundary Bottleneck & The Spectral Lens (`lem:lens`)

Plug our cheap catalytic $\operatorname{Tag}(h, h)$ gates (Theorem 3.9, size overhead $O(h^r)$ with $r = a/4$) into Exact Descent (Proposition 4.3, interior saving $h^a$):
- In **one** round, the interior size per copy drops by $h^{a - r} \gg h^{a/2}$!
- **The catch:** Every substituted $\operatorname{Tag}(h, h)$ gate exposes *new open catalyst ports*! If we try to run a second round of compression, those open catalyst ports count as boundary bits $e$, ruining our boundary budget $e \le V / w^{A'}$!

**The Geometric Cure — Splicing Rails Through a Spectral Lens:**  
Place $L = g^k$ copies of our approximate network $X$ at the cells of a $k$-dimensional grid $\{3, 6, \dots, 3g\}^k$, and place $2k$ **foci** far away at $\pm R e_j$ ($R \ge 8g$). For each external catalyst pair in direction $j$, run a **rail** from $-R e_j$, through the $g$ consecutive cells of one grid line (connecting cell $x$'s $+e_j$ catalyst port directly to cell $x + 3e_j$'s $-e_j$ catalyst port!), and out to $+R e_j$!

Because $g$ cells now **share** a single external pair at $\pm R e_j$, the number of open catalyst ports per copy drops by a factor of **$g$**!

![The Spectral Lens: rails on a 2D grid connected to far foci +-Re_j](../../figures/fig_4_3_spectral_lens.png)

> **Lemma 4.5 (Lens Estimate — `lem:lens`):**  
> Let $E$ external rail pairs run from $-R e_j$ to $+R e_j$ across the $g^k$-cell grid, where each cell replaces $f \otimes I_X$ by $X$ with gap $D > 0$ (summed over at most $2^\ell$ choices of wiring/local settings). Then the difference between the exact and approximate sums has price at most:
> $$2RE - D + O_k\!\left(\frac{E g^2}{R}\right) + 2kR\bigl(\ell + g^k\bigr).$$

### Proof (Pythagorean Geometry!)
Expand the difference multilinearly across the $g^k$ cells; every term has at least $i \ge 1$ erroneous cells ($X - f \otimes I_X$).
- At cell $x$, place incoming/outgoing direction-$j$ ports at $x - e_j$ and $x + e_j$ (budget $2$ per passage). Each erroneous cell saves $D$ from its local budget!
- Interior links between consecutive cells along a rail have length $3 - 2 = 1$ (zero waste—purely longitudinal!).
- Only the **two sloping end-links** from the foci $\pm R e_j$ to the first/last cell of the rail have any perpendicular offset $u$ ($\|u\|^2 \le 9(k-1)g^2$) and longitudinal span $a \ge R/2$. By elementary algebra:
  $$\sqrt{a^2 + \|u\|^2} - a = \frac{\|u\|^2}{\sqrt{a^2 + \|u\|^2} + a} \le \frac{\|u\|^2}{2a} = O_k\!\left(\frac{g^2}{R}\right)!$$
- Every rail's longitudinal pieces telescope to **exactly $2R$**! So an $i$-error term costs at most $2RE + C_k E g^2/R - iD$. Summing over $\le 2^{\ell + g^k}$ terms adds at most $2kR(\ell + g^k)$! $\blacksquare$

### Grid Reuse (`lem:reuse`)
Choosing $R = V^{o(1)}$ large enough that $E g^2 / R = o(D)$ and $R g^k = o(D)$, and rescaling the lens foci $\pm R e_j$ back to unit frames $\pm e_j$ (dividing all prices by $R$), preserves gap **$D / (2R) = V^{1 - o(1)}$** while dividing the number of open catalyst pairs per copy by **$g$**!

---

## 2. Iterating the Descent: Amortized Simulation (`thm:collapse`)

Now we can iterate compression as many fixed rounds $L$ as we want—beating **any** fixed polylogarithmic factor $w^A = (\log_2 V)^A$!

> **Theorem 4.6 (Amortized Simulation — `thm:collapse`):**  
> For every sufficiently large fixed integer $A$, there is a constant $A' > A$ such that for $V = 2^w$ ($w$ sufficiently large), **any** trivalent bit network ("tick") of size $\le V$ with at most $V / w^{A'}$ open pins admits a batch size $q \le V^{o(1)}$ and a trivalent network of size at most
> $$\frac{q V}{w^A}$$
> approximating $q$ independent copies of the tick, with gap at least $V^{1 - o(1)}$ pointwise in their separate pins!

### Proof (Fixed $L$-Round Induction!)
Take $a \in (0, 1)$ from Proposition 4.3, set $r = a/4$ in Theorem 3.9, put $b = a/2$, $L = \lceil A/b \rceil$, $A' = \lceil bL + 4 \rceil$, and $h = w - \lceil A' \log_2 w \rceil$ ($N = 2^h \approx V / w^{A'}$).

At round $i = 0, 1, \dots, L$, maintain a network $G_i$ approximating $q_i \le V^{o(1)}$ ticks with pointwise gap $V^{1 - o(1)}$, size per tick $\le V / w^{bi}$, and open bits per tick $\le 2V / w^{A'}$:
1. **Compress:** Apply Proposition 4.3 to $G_i^{\otimes d}$ ($d = 2^{O((\log h)^2)}$), shrinking interior size by $h^a$.
2. **Substitute:** Replace every $\operatorname{Tag}(h, h)$ call by Theorem 3.9's catalytic approximation (size overhead $O(h^r)$). By the Substitution Lemma (Chapter 3.3), the gap stays $V^{1 - o(1)}$, and the new size per tick is:
   $$O\!\left(\frac{V}{w^{bi + a - r}} + \frac{V\operatorname{polylog} w}{w^{A' - r}}\right) \le \frac{V}{w^{b(i+1)}}!$$
3. **Reuse catalysts on a grid:** Apply **Grid Reuse (`lem:reuse`)** with side length $g = \lceil w^{A'} \rceil$. This multiplies the batch size by $g^k$ ($q_{i+1} = g^k d q_i \le V^{o(1)}$), preserves gap $V^{1 - o(1)}$, and **cuts open catalyst bits per tick by $g$** (back below $V / w^{A'}$)!

After $L$ rounds, $bL \ge A$ gives amortized size $\le qV / w^A$! $\blacksquare$

---

## Exercises

1. **Check the Pythagorean excess:** Verify the algebraic identity $\sqrt{a^2 + u^2} - a = \frac{u^2}{\sqrt{a^2 + u^2} + a} \le \frac{u^2}{2a}$ by multiplying numerator and denominator by $\sqrt{a^2 + u^2} + a$.
2. **Why $g = \lceil w^{A'} \rceil$ works:** At round $i$, the total number of catalyst pairs before reuse is at most the network size $V^{1+o(1)}$, so per tick it is at most $V$. Dividing by $g = \lceil w^{A'} \rceil$ drops open catalyst pairs per tick to $\le V / w^{A'}$, matching the pin budget! Check that $q_L = (g^k d)^L$ is still $V^{o(1)}$ for fixed $L, k, A'$.
