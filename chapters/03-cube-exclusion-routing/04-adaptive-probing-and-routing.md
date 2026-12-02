# Chapter 3.4: Adaptive Probing & Multidirectional Routing

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `protocol.tex` (& `probing-appendix.tex`, `two.tex`)  
> **Prerequisites:** [Chapter 3.3](03-catalysts-and-tagged-permutations.md), [Appendix E.5](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 3.5: Almost-Linear Tagged Permutations](05-almost-linear-tagged-permutations.md)

---

## Learning Goals
- Understand the **Black-Box Contract** of Theorem `thm:protocol` (Multidirectional Routing Protocol): an exact sum identity for payload matching $\otimes$ catalysts obeying the tight link budget $\sum (\lambda y + t^p) \le 10n + 2MN_c/w$.
- See the geometric intuition of **local probing**: long catalyst wires of length $M$ along $\pm M e_j$ act as coordinate rulers; cube exclusion prevents hiding displacement in a $(k+1)$-st perpendicular direction!
- Understand how **strongly convex potentials**, **Fenchel conjugates**, and **Bregman divergence** $\mathcal{D}_f(x', x)$ turn consistent local prices into profitable "probe" links.

---

## 1. What the Routing Protocol Delivers (Black-Box Contract)
- *[PSEUDO-TEXT]* State Definition `def:protocol` and Theorem `thm:protocol` clearly:
  - $O(n)$ sites on layers $0$ and $\pm M e_j$, $N_c = O(nw)$ catalyst bits, advised RAM control with $O(nh\operatorname{polylog} h)$ selector bits.
  - Every accepted term obeys $\sum_{\text{links}} (\lambda y + t^p) \le 10n + 2MN_c / w$.
  - Preview *why* this budget is lethal in Chapter 3.5: terms spending too little on catalysts get pruned as low-price error; surviving terms have $\le 11n$ budget left for cross-layer/positive-scale payload routing!

## 2. Adaptive Probing with Convex Potentials (`prop:adaptive-probing`)
- *[PSEUDO-TEXT]* Introduce commodities, outstanding bit inventories $z$, provisional prices $x \in [0, a]$, and local ball spectral-consistency tests.
  - **If a local ball test fails:** Compactness + Strassen comparison gives a local exact tensor identity replacing expensive demands with a strictly cheaper sum!
  - **If local tests pass:** Buying a set of "probe" links forces prices to adjust from $x$ to $x'$; when $\frac{s}{2}\mathcal{D}_f(x', x) > P$, the drop in the Fenchel-dual potential $F_s(z) = \max_x \{\langle z,x\rangle - s f(x)\}$ strictly pays for the probes' capacity fee $P$!

## 3. Why Cube Exclusion Makes Long Chains Pay for Probes
- *[PSEUDO-TEXT]* Geometric intuition: a move $b \to c = b + u$ measured against a far catalyst end at $c + M\alpha$ shifts distance by $\langle u, \alpha \rangle + O(M^{-1})$.
- Along a chain of $H$ moves with measured displacement $> \tau$, the total distance is $\gtrsim H\tau > 1$ (no extra $(k+1)$-st direction exists to bend away!). Buying a length-$1$ probe between the chain's endpoints forces displacements to shrink, creating the Bregman divergence surplus!
- **[PLANNED FIGURE `fig_3_4_catalyst_ruler.png`]:** A chain of short moves measured by long catalyst wires $\pm M e_j$, with a shortcut probe link connecting the chain's ends.
