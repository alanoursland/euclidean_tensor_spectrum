# Appendix A: Linear Algebra & Multi-Index Arrays Refresher

> **Status:** `Skeleton / Pseudo-text`  
> **Tier:** 1 (True Baseline Refresher)

---

## Scope (Only What This Book Uses)
1. **Vector Spaces Over Arbitrary Fields $k$:** Why we write $k^n$ instead of $\mathbb{R}^n$ or $\mathbb{C}^n$, and what changes (and doesn't change) over finite fields $\mathbb{F}_p$ (e.g., characteristic $2$ where $1+1=0$).
2. **Bases, Duals, and Covectors:** A linear functional $\xi: V \to k$ as "contracting an index with a covector."
3. **Multi-Index Arrays (Tensors) & Tensor Products:** Reading $T = \sum T_{i_1 \dots i_r} e_{i_1} \otimes \dots \otimes e_{i_r}$, grouping indices, and tensor rank $R(T)$.
4. **Flattening a Tensor into a Matrix:** Partitioning sites $J = A \sqcup B$ turns a tensor into a matrix of size $(\prod_{a\in A} d_a) \times (\prod_{b\in B} d_b)$; its **flattening rank** is ordinary matrix rank.
5. **Inner Products, Norms, and the Parallelogram Law:** Why $\|u+v\|^2 + \|u-v\|^2 = 2(\|u\|^2 + \|v\|^2)$ characterizes Euclidean norms (Jordan–von Neumann theorem).
6. **Singular Value Decomposition (SVD) & Polar Decomposition:** Used in Chapter 2.3 to turn near-isometries $A$ into exact isometries $J = A(A^*A)^{-1/2}$ and write contractions as convex combinations of orthogonal maps.
- **[PLANNED FIGURE `fig_appA_flattening.png`]:** Visual diagram of flattening a 3-party tensor into a matrix across a cut.
