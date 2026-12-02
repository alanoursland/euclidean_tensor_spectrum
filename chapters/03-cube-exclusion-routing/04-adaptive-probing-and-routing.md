# Chapter 3.4: Adaptive Probing & Multidirectional Routing

> **Status:** `Draft`  
> **Source:** `protocol.tex` (& `probing-appendix.tex`, `two.tex`)  
> **Prerequisites:** [Chapter 3.3](03-catalysts-and-tagged-permutations.md), [Appendix E.5 (Bregman Divergence)](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 3.5: Almost-Linear Tagged Permutations](05-almost-linear-tagged-permutations.md)

---

## Learning Goals
By the end of this chapter, you will understand:
- **The Black-Box Contract** of **Theorem 3.7 (`thm:protocol`)**: an exact ordinary-sum routing identity for a payload matching $\otimes$ catalysts, controlled by a fast advised RAM and obeying a tight link-budget inequality.
- **How Adaptive Probing (`prop:adaptive-probing`) works:** Local spectral price tests either fail (giving an exact local wire-replacement identity!) or pass (allowing shortcut **probe** links whose Bregman divergence drop $\frac{s}{2}\mathcal{D}_f(x', x)$ strictly pays their capacity fee $P$).
- **Why Cube Exclusion is the geometric engine:** Long catalyst wires $\pm M e_j$ act as coordinate rulers; because no $(k+1)$-st perpendicular direction exists, long chains of moves *must* travel far and pay for shortcut probes!

---

## 1. Black-Box Contract: The Multidirectional Routing Protocol

Given a permutation $\pi$ of $n = 2^h$ records of width $w$ ($h \le w \le h^A$), let $M_\pi$ be the payload-matching tensor ($q_i = p_{\pi(i)}$). We want an **exact** ordinary-sum identity over $F$ for $M_\pi \otimes I$, where $I$ is a fixed set of $N_c = O(nw)$ catalyst wire pairs stretched between opposite layer coordinates $-M e_j$ and $+M e_j$ ($1 \le j \le k$, $M > 1$ a fixed integer).

> **Theorem 3.7 (Multidirectional Routing Protocol — `thm:protocol`):**  
> Let $F$ be a finite field whose largest spectral flat has dimension $k$. For every $A > 1$, every rational $p > 1$, and all sufficiently large integers $W$ (with $pW \in \mathbb{Z}$ and $T_0 = 2^{-W}$), there is a routing protocol with the following properties (uniformly in $h, w$, and $\pi$):
> 1. **Fixed layout:** $O(n)$ sites placed in layers $0$ and $\pm M e_j$, with $N_c = O(nw)$ catalyst pairs between $-M e_j$ and $+M e_j$ (independent of $\pi$ and selectors).
> 2. **Fast deterministic control:** An advised Word RAM reads $\pi$ and an $O(nh\operatorname{polylog} h)$-bit **selector**, runs in $O(n\operatorname{polylog} h)$ word steps, rejects invalid selectors, and outputs one term per accepted selector.
> 3. **Structured links:** Each term installs equality links between slots within fixed groups of scale $t = 0$ (group size $O(1)$, cross-layer links have length charge $\lambda \ge \text{Euclidean layer distance}$) or scale $t = T_0$ (group size $\le 2^{T_0 h + o(h)}$, $\lambda = 1$). Each link has width $yw$ bits.
> 4. **Tight link budget:** Every accepted term obeys
>    $$\sum_{\text{links}} \bigl(\lambda y + t^p\bigr) \le 10n + \frac{2M N_c}{w}.$$

**Why is inequality (4) so lethal?**  
In Chapter 3.5, we will place the layers at $\pm e_j$ (scaled by $1/M$):
- Every term that spends **less than** $\frac{2MN_c}{w} - n$ on cross-layer (catalyst) links has spectral price at most $2N_c - nw/M$—strictly below the through-price $2N_c$! So we can **discard (prune)** all such terms into the error!
- Every **surviving** term has already spent $\ge \frac{2MN_c}{w} - n$ on cross-layer links, leaving at most **$11n$** of total budget $\sum_{t>0}(\lambda y + t^p)$ for *all* positive-scale payload links combined! That forces the routing into tiny recursive calls!

---

## 2. Opening the Hood: Adaptive Probing via Bregman Divergence

How do you build an exact identity obeying such a tight budget? You run a **primal-dual convex optimization game** on the outstanding wire demands ("commodities"):

1. **Inventory & Provisional Prices:** Each commodity $i$ (a pair of sites with a bounded-hop core route of length $\le a_i$) has an outstanding bit inventory $z_i$ (in units of $w$). Given a smooth, strongly convex score $f(x)$ on the box $x \in [0, a]$ and parameter $s \in (0, 1]$, define the Fenchel-dual potential and marginal prices ([Appendix E.5](../../appendices/E-math-toolboxes.md#e5-convex-conjugates--bregman-divergence)):
   $$F_s(z) = \max_{0 \le x \le a} \bigl\{\langle z, x \rangle - s f(x)\bigr\}, \qquad x_s(z) = \operatorname{argmax}_{0 \le x \le a} \bigl\{\langle z, x \rangle - s f(x)\bigr\}.$$
   As $s \downarrow 0$, $F_s(z)$ approaches $\langle a, z \rangle$ (the trivial cost of routing everything along the core).

2. **Local Spectral Consistency Tests:** Around every site, take a bounded-radius ball in the core graph and ask: *Does there exist a spectral price system over $F$ matching the provisional prices $x_i$ on this ball, giving every catalyst pair price $2M$, and respecting every core (and purchased probe) link length?*
   - **Case A — A local ball test fails:** Compactness of the spectrum + Strassen's Strict Spectral Comparison (Chapter 1.2) produces a **fixed finite table of exact local tensor identities** where every summand replaces the expensive inventory with strictly cheaper wire demands! Replacing those demands drops $F_s(z)$ directly!
   - **Case B — Local tests are consistent (pass):** Now we buy a bounded-degree batch of shortcut links called **probes** (total capacity fee $P = \frac{1}{n}\sum_{\text{probes}} t_e^p$). Adding these new length constraints forces any consistent price vector $x'$ to move away from $x$!

> **Proposition 3.8 (Adaptive Probing Criterion — `prop:adaptive-probing`):**  
> If whenever local tests are core-consistent with positive excess ($f(x) > j(s)$), the control can select probes such that every probe-consistent $x'$ satisfies
> $$\frac{s}{2}\,\mathcal{D}_f(x', x) > P \qquad \bigl(\mathcal{D}_f(x', x) = f(x') - f(x) - \langle \nabla f(x), x' - x \rangle\bigr),$$
> then iterating local replacements and probe purchases produces the full routing protocol of Theorem 3.7!

---

## 3. Why Cube Exclusion Makes Shortcut Probes Profitable

Where does our **maximal flat dimension $k$** enter? Right inside the Bregman inequality $\frac{s}{2}\mathcal{D}_f(x', x) > P$!

![Catalyst rulers and shortcut probe link along a chain of moves](../../figures/fig_3_4_catalyst_ruler.png)

1. **Catalysts as $k$-dimensional coordinate rulers:** Attach a column of $k$ catalyst pairs at $\pm M e_j$ to each position along a subdivided permutation routing network. In a Euclidean $k$-frame, if a site moves from $b$ to $c = b + u$ ($\|u\| \le 1$), its distance to the far catalyst end at $c + M e_j$ minus $M$ reads off the exact signed coordinate $\langle u, e_j \rangle + O(M^{-1})$!
2. **Cube exclusion blocks transverse escape:** What if a local spectral space tries to move $b \to c$ in a *$(k+1)$-st perpendicular direction* so that all $k$ catalyst projections read $0$ while $d(b, c)$ stays large? In the limit $M \to \infty$, that perpendicular segment together with the $k$ catalyst axes would build the **excluded $(k+1)$-cube $Q_{k+1}$** (Chapter 3.1)! Therefore, *every* local move's distance is faithfully captured by its $k$ catalyst-ruler readings!
3. **Long chains force shortcut probes to pay:** Along a chain of $H$ consecutive moves whose measured displacements along some coordinate direction all exceed $\tau > 0$, the signed coordinates **add up**, forcing the chain's endpoints to be at distance $\gtrsim H\tau > 1$! When the control purchases a **probe link of length $1$** connecting the chain's endpoints, the endpoints can no longer stay distance $H\tau > 1$ apart—forcing at least one measured displacement along the chain to shrink sharply, creating a Bregman divergence surplus $\frac{s}{2}\mathcal{D}_f(x', x) > P$! $\blacksquare$

---

## Exercises

1. **Catalyst ruler expansion:** For $u \in \mathbb{R}^k$ with $\|u\| \le 1$, unit vector $\alpha$, and large $M$, verify via Taylor expansion that $\|M\alpha + u\| - M = \langle u, \alpha \rangle + O(M^{-1})$.
2. **Budget check:** In Theorem 3.7, if a term spends at least $\frac{2MN_c}{w} - n$ on cross-layer links, show immediately from $\sum_{\text{all links}} (\lambda y + t^p) \le 10n + \frac{2MN_c}{w}$ that the remaining links satisfy $\sum_{t > 0} (\lambda y + t^p) \le 11n$.
