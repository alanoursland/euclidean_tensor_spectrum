# Appendix A: Linear Algebra & Multi-Index Arrays Refresher

> **Status:** `Draft`  
> **Tier:** 1 (Baseline Refresher) — *Only the exact linear algebra used in this book.*

---

## A.1 Vector Spaces Over Arbitrary Fields $k$

In introductory linear algebra, scalars usually come from $\mathbb{R}$ or $\mathbb{C}$. In this book, tensors live over an **arbitrary field** $k$—including:
- $\mathbb{R}$ and $\mathbb{C}$ (characteristic $0$),
- $\mathbb{Q}$ (rational numbers, characteristic $0$), and
- Finite prime fields $\mathbb{F}_p = \{0, 1, \dots, p-1\}$ with arithmetic modulo a prime $p$ (characteristic $p$).

Why does characteristic matter? In $\mathbb{F}_2$, $1 + 1 = 0$, so you cannot divide by $2$, and a closed loop of a binary wire $\sum_{i=0}^1 1 = 2$ evaluates to $0$! Whenever a construction in this paper works over $\mathbb{Z}$ (using only integer additions/multiplications, like the exterior-algebra identity $D_j L_i + L_i D_j = \delta_{ij} I$ in Chapter 1.3 or the shifted crossing identity in Chapter 1.4), reducing coefficients modulo $p$ makes it work automatically over **every** field $k$.

Every finite-dimensional vector space of dimension $d$ over $k$ is isomorphic to $k^d$ with standard basis $e_1, \dots, e_d$ (or $e_0, \dots, e_{d-1}$ for binary indices).

---

## A.2 Duals, Covectors, and Bilinear Contraction

A **covector** (linear functional) on $k^d$ is a linear map $\xi: k^d \to k$, represented by a row vector $(\xi_1, \dots, \xi_d)$ acting via $\xi(v) = \sum_{i=1}^d \xi_i v_i$.

In tensor notation, applying a covector $\xi$ to one index (or "leg") of a multi-index array $T$ is called **contracting** that leg with $\xi$:
$$(\xi \cdot T)_{j,k} = \sum_{i=1}^{d_1} \xi_i T_{i,j,k}.$$
More generally, **bilinear contraction** between two tensors sums over a shared index:
$$\sum_{i=1}^q A_{\dots, i} B_{i, \dots}.$$
Note that even over $\mathbb{C}$, contraction in this paper is **bilinear** ($\sum_i a_i b_i$, *not* Hermitian $\sum_i \overline{a_i} b_i$).

---

## A.3 Multi-Index Arrays (Tensors), Tensor Products, and Tensor Rank

Given a finite set of **sites** (or **parties**) $J = \{1, \dots, r\}$ with local spaces $k^{d_1}, \dots, k^{d_r}$, a **tensor** $T \in k^{d_1} \otimes \dots \otimes k^{d_r}$ is simply a $d_1 \times \dots \times d_r$ array of scalars $T_{i_1, \dots, i_r} \in k$:
$$T = \sum_{i_1=1}^{d_1} \cdots \sum_{i_r=1}^{d_r} T_{i_1, \dots, i_r}\, e_{i_1} \otimes \cdots \otimes e_{i_r}.$$

- A **simple (rank-1) tensor** is an outer product $v^{(1)} \otimes \dots \otimes v^{(r)}$ with entry $v^{(1)}_{i_1} \cdots v^{(r)}_{i_r}$.
- The **tensor rank** $R(T)$ is the smallest integer $R$ such that $T$ is a sum of $R$ simple tensors.
- If we place two tensors $X$ and $Y$ on the *same* set of sites $J$, their **tensor product** $X \otimes Y$ groups the two spaces at each site $j \in J$ into $k^{d_j} \otimes k^{d'_j} \cong k^{d_j d'_j}$.

---

## A.4 Flattening a Tensor into a Matrix

Partition the sites $J$ into two nonempty subsets $A$ and $B$ (a **cut** $A \mid B$). Grouping all indices in $A$ into a single "row" multi-index and all indices in $B$ into a single "column" multi-index turns $T$ into an ordinary matrix $M$ of size $(\prod_{a\in A} d_a) \times (\prod_{b\in B} d_b)$.

![Flattening a 3-party tensor across a cut](../figures/fig_appA_flattening.png)

The ordinary matrix rank $\operatorname{rank}(M)$ is called the **flattening rank** of $T$ across the cut $A \mid B$.

> **Key Fact:** Flattening rank across any fixed nontrivial cut $A \mid B$ is our very first example of a **spectral point** (Chapter 0.2):
> - Local linear maps at each site become left/right matrix multiplications on $M$, which cannot increase $\operatorname{rank}(M)$.
> - Tensor product becomes Kronecker product $M_X \otimes M_Y$, whose rank multiplies: $\operatorname{rank}(M_X \otimes M_Y) = \operatorname{rank}(M_X)\operatorname{rank}(M_Y)$.
> - Direct sum becomes block-diagonal matrix $\operatorname{diag}(M_X, M_Y)$, whose rank adds: $\operatorname{rank}(M_X \oplus M_Y) = \operatorname{rank}(M_X) + \operatorname{rank}(M_Y)$.

---

## A.5 Inner Products, Norms, and the Parallelogram Law

In Part I, sites are placed in a real normed space or **real Hilbert space** $K$ (a complete inner-product space, such as $\mathbb{R}^d$ or $\ell^2$).

For any norm $\|\cdot\|$ on a real vector space $V$:
- The **dual norm** on linear functionals $f \in V^*$ is $\|f\|_* = \sup_{\|v\| \le 1} f(v)$.
- **Jordan–von Neumann Theorem:** A norm $\|\cdot\|$ comes from an inner product ($\|v\| = \sqrt{\langle v, v\rangle}$) **if and only if** it obeys the **parallelogram law**:
  $$\|u + v\|^2 + \|u - v\|^2 = 2\bigl(\|u\|^2 + \|v\|^2\bigr) \qquad \forall\, u, v \in V.$$
  In fact, if $\|u+v\|^2 + \|u-v\|^2 \le 2(\|u\|^2 + \|v\|^2)$ holds for all $u,v$, plugging in $u' = u+v$ and $v' = u-v$ immediately proves the reverse inequality! (We use this exact 1-line trick in Chapter 1.4 to prove **Norm Rigidity**.)

---

## A.6 SVD and Polar Decomposition (Used in Chapter 2.3)

Every real $N \times m$ matrix $A$ ($N \ge m$) has a **Singular Value Decomposition (SVD)** $A = U \Sigma V^T$, where $U, V$ have orthonormal columns and $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_m)$ with singular values $\sigma_i \ge 0$.

Two consequences appear directly in Chapter 2.3 (*From Finite Flats to Hilbert Space*):
1. **Polar Decomposition:** If $A$ has full column rank (so $A^T A$ is invertible), then
   $$J = A (A^T A)^{-1/2} = U V^T$$
   is an **exact linear isometry** ($\|Jv\| = \|v\|$). When $A^T A \approx I_m$, $J$ is very close to $A$ in operator norm.
2. **Contractions as Convex Combinations of Orthogonal Maps:** If $L: \mathbb{R}^m \to \mathbb{R}^m$ is a linear contraction ($\|L\| \le 1$, so every singular value $\sigma_i \in [0, 1]$), each $\sigma_i$ is a convex combination of $+1$ and $-1$. Therefore $\Sigma$ is a convex combination of diagonal sign matrices $\operatorname{diag}(\pm 1, \dots, \pm 1)$, and $L = U \Sigma V^T$ is a convex combination of **orthogonal maps**! Combined with joint convexity and isometry invariance, this instantly yields $H(T; Lx) \le \|L\|\, H(T; x)$.
