# Chapter 0.1: Tensors as Wires and Networks

> **Status:** `Skeleton / Pseudo-text`  
> **Prerequisites:** [Appendix A: Linear Algebra](../../appendices/A-linear-algebra-refresher.md)  
> **Next:** [Chapter 0.2: Strassen's Asymptotic Spectrum](02-strassens-asymptotic-spectrum.md)

---

## Learning Goals
- View any multi-index tensor as a box with "legs" (ports) placed at spatial **sites** (parties).
- Recognize the two fundamental building blocks: **wires** $E_{ab}(q)$ and **shared-label diagonals** $\Delta_S(q)$.
- Understand **contraction** (connecting wires), **local restriction** ($X \le Y$), **tensor product** ($X \otimes Y$), and **direct sum** ($X \oplus Y$) visually and algebraically.

---

## 1. The Big Question & Opening Visual
- *[PSEUDO-TEXT]* Introduce a tensor not as a scary coordinate array, but as a multi-party communication/computation object: each index lives at a physical location ("site" or "party").
- *[TOY EXAMPLE]* A 2-party binary wire $e_0 \otimes e_0 + e_1 \otimes e_1$ between sites $x$ and $y$. Show explicitly how contracting one leg of a wire with another tensor moves that tensor's index from $x$ to $y$ ("teleporting an index along a wire").
- **[PLANNED FIGURE `fig_0_1_wire_teleport.png`]:** Side-by-side diagram showing a tensor $T$ at site $x$, a wire $E_{xy}(2)$, and the contracted result moving the leg to $y$.

## 2. Wires, Shared Labels, and Placements
- *[PSEUDO-TEXT]* Define a **placement** $x = (x_1, \dots, x_r)$ of a tensor's $r$ indices at sites in a space. Multiple indices at the same site get grouped together (tensor product of local spaces).
- Define the **$q$-dimensional wire** $E_{ab}(q) = \sum_{j=1}^q e_j \otimes e_j$ and the **shared-label diagonal** $\Delta_S(q) = \sum_{j=1}^q \bigotimes_{s \in S} e_j$.
- *[TOY EXAMPLE]* Compare the two tensors on a triangle (Paper Figure 1):
  1. $\Delta_{\{a,b,c\}}(2)$: one bit shared by all 3 vertices.
  2. $E_{ab}(2) \otimes E_{bc}(2) \otimes E_{ca}(2)$: three independent bits along the edges (which is also $2 \times 2$ matrix multiplication!).
- **[PLANNED FIGURE `fig_0_1_triangle_comparison.png`]:** Matplotlib recreation of Paper Figure 1 (shared bit = $P/2$ vs. three independent edge wires = $P$).

## 3. Combining and Transforming Tensors
- *[PSEUDO-TEXT]* Define the three algebraic operations on a fixed finite set of sites $J$:
  - **Restriction ($X \le Y$):** Apply one local linear map $A_j$ at each site $j \in J$ (no communication between sites!).
  - **Tensor product ($X \otimes Y$):** Place two tensors side-by-side in parallel at every site.
  - **Direct sum ($X \oplus Y$):** Place two tensors in separate orthogonal blocks at *every* site (distinguishable at every party!).
- Emphasize the crucial distinction between **direct sum** ($X \oplus Y$) and **ordinary sum** ($X + Y$): $X + Y$ is always a *restriction* of $X \oplus Y$ (apply $[I \mid I]$ at each site).
- Briefly preview **trivalent bit networks** (used heavily in Units 3–4): graphs where every vertex has degree $\le 3$ and every edge is a binary wire.

## 4. Exercises (Planned)
1. Show that $E_{ab}(2) \otimes E_{bc}(2) \ge E_{ac}(2)$ by writing down the explicit local linear map at site $b$.
2. Show that for any tensor $T$ of tensor rank $R$, $\Delta_J(1) \le T \le \Delta_J(R)$ (assuming $T \ne 0$).
3. Explain why $X + Y \le X \oplus Y$, and give an example where $X + Y$ has strictly smaller matrix rank than $X \oplus Y$.
