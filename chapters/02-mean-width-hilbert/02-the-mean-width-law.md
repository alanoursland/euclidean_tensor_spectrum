# Chapter 2.2: The Mean-Width Law

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `ew.tex` (§2.2)  
> **Prerequisites:** [Chapter 2.1](01-copying-labels-and-submodularity.md), [Appendix C](../../appendices/C-probability-and-gaussians.md), [Appendix E.4](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 2.3: From Finite Flats to Hilbert Space](03-from-flats-to-hilbert-space.md)

---

## Learning Goals
- Understand the **support function** $s_K(u)$ and **normalized Gaussian mean width** $W(K) = \sqrt{2\pi}\,\mathbb{E} s_K(G)$.
- Follow the 5-step proof of **Theorem (Mean Width of a Shared Label)**: on any spectral flat $\mathbb{R}^D$, $\delta(V) = W(V)$ for every finite set $V$.
- See why for any planar convex polygon $K$, $W(K) = \frac{1}{2}\operatorname{per}(K)$.

---

## 1. Support Functions & Normalized Mean Width
- *[PSEUDO-TEXT]* Define $s_K(u) = \max_{x\in K}\langle u, x\rangle$ and the projected width in direction $u$: $s_K(u) + s_K(-u)$.
- Define normalized mean width:
  $$W(K) = \sqrt{2\pi}\,\mathbb{E}\,s_K(G), \qquad G \sim N(0, I_D).$$
- Check concrete examples:
  - Singleton: $W(\{x\}) = 0$.
  - Segment of length $L$: $W([0, L e_1]) = L$.
  - Triangle / planar convex polygon: $W(K) = \frac{1}{2}\operatorname{per}(K)$!
- **[PLANNED FIGURE `fig_2_2_mean_width_projections.png`]:** A convex polygon projected onto several unit directions $u$, illustrating $s_K(u) + s_K(-u)$ and why the average equals half the perimeter.

## 2. The 5-Step Proof of $\delta(V) = W(V)$
- *[PSEUDO-TEXT]* Assume $\delta$ is homogeneous first, then remove homogeneity at the end ($t \downarrow 0$ and $t \to \infty$ both give $W(K)$, trapping $t=1$!).
  1. **Convex hull invariance:** Adding a leg inside $\operatorname{conv}(V)$ doesn't change $\delta$, so $\delta(V) = \delta(K)$.
  2. **Minkowski subadditivity:** Joint convexity on pairs $(x_i, y_j)$ gives $\delta(K + L) \le \delta(K) + \delta(L)$ $\implies$ Lipschitz in Hausdorff distance!
  3. **Exact segment additivity:** Submodularity + telescoping $K + [0, mv]$ gives $\delta(K + [0, v]) = \delta(K) + |v|$.
  4. **Exact triangle additivity (the gem!):** Notice that $T + (-T)$ is the Minkowski sum of the three edge segments of $T$! Therefore:
     $$\delta(K) + 2W(T) = \delta(K + T + (-T)) \le \delta(K + T) + W(T) \le \delta(K) + 2W(T)$$
     forcing $\delta(K + T) = \delta(K) + W(T)$!
  5. **Triangle density $\implies$ all polytopes:** Approximate $s_K$ uniformly by $s_{P_+} - s_{P_-}$ where $P_\pm$ are Minkowski sums of scaled triangles (`lem:triangle-density`, proved via signed measures + Gaussian smoothing + Hahn–Banach).
- **[PLANNED FIGURE `fig_2_2_triangle_minkowski.png`]:** Visual proof that $T + (-T)$ is a hexagon equal to the Minkowski sum of the three edge segments of $T$!

## 3. Exercises (Planned)
1. Compute $W(K)$ for the unit square $[0,1]^2$ (ans: $2$) and the unit cube $[0,1]^3$ (ans: $3$ — why?).
2. Verify visually and algebraically that $T + (-T) = [0, e_1] + [0, e_2] + [0, e_3]$ (up to translation) for any triangle $T$.
3. Explain why removing homogeneity at the end works because $\delta(tK)/t$ is nondecreasing in $t$.
