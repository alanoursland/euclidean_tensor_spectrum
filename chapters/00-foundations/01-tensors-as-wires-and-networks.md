# Chapter 0.1: Tensors as Wires and Networks

> **Status:** `Draft`  
> **Prerequisites:** [Appendix A: Linear Algebra & Multi-Index Arrays](../../appendices/A-linear-algebra-refresher.md)  
> **Next:** [Chapter 0.2: Strassen's Asymptotic Spectrum](02-strassens-asymptotic-spectrum.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- View any tensor as a collection of indices placed at spatial **sites** (parties).
- Recognize the two fundamental building blocks of the framework: **wires** $E_{ab}(q)$ and **shared-label diagonals** $\Delta_S(q)$.
- Work fluently with **contraction**, **local restriction** ($X \le Y$), **tensor product** ($X \otimes Y$), **direct sum** ($X \oplus Y$), and **ordinary sum** ($X + Y$).

---

## 1. The Big Question: What Does a Wire Cost?

Imagine two locations in space, $x$ and $y$, separated by a Euclidean distance $\|x - y\|$. Consider the simple $2 \times 2$ tensor
$$E_{xy}(2) = e_0 \otimes e_0 + e_1 \otimes e_1,$$
where the first index is placed at site $x$ and the second index is placed at site $y$.

Notice that its entries are $1$ when both indices carry the **same binary label** ($0,0$ or $1,1$) and $0$ otherwise. Why does the paper call this tensor a **binary wire**?

Suppose you have *any* other tensor $T$ with a two-dimensional index $i$ sitting at site $x$. If you **contract** (sum over $i$) that index of $T$ with the first index of $E_{xy}(2)$ at site $x$:
$$\sum_{i \in \{0, 1\}} T_{\dots, i, \dots} \, (e_i)_x \otimes (e_i)_y \quad \longmapsto \quad \sum_{i \in \{0, 1\}} T_{\dots, i, \dots} \, (e_i)_y,$$
the coefficient array of $T$ does not change at all—only the **location** of index $i$ has moved from $x$ to $y$!

![Teleporting a tensor index along a binary wire](../../figures/fig_0_1_wire_teleport.png)

> **The Central Question of the Book:**  
> Can we assign a nonnegative "price" $H(T; x)$ to *every* tensor $T$ whose indices are placed in Euclidean (or Hilbert) space so that:
> 1. A binary wire $E_{xy}(2)$ costs **exactly** its Euclidean length $\|x - y\|$, and
> 2. Performing local linear operations at each site can never increase the price, while putting independent tensors side-by-side adds their prices?

In particular, if such a price system exists, moving a binary index of $T$ from $x$ to $y$ uses one wire $E_{xy}(2)$ and a local contraction at $x$, so it can increase $T$'s price by at most $\|x - y\|$.

---

## 2. Placements, Wires, and Shared Labels

Let $k$ be any field (for example $\mathbb{R}$, $\mathbb{C}$, $\mathbb{Q}$, or a finite field $\mathbb{F}_p$). Fix a finite set $J$ of at least two **sites** (also called **parties**).

- A **tensor on $J$** assigns a finite-dimensional vector space $k^{d_j}$ to each site $j \in J$ and lives in $\bigotimes_{j \in J} k^{d_j}$.
- A **placement** $x = (x_1, \dots, x_r)$ assigns the $r$ indices of a tensor $T$ to sites in a space. If two or more indices land at the *same* site, we simply group their vector spaces together via tensor product ($k^{d_1} \otimes k^{d_2} \cong k^{d_1 d_2}$). If a site in $J$ receives no indices of $T$, we adjoin a trivial $1$-dimensional factor $k^1$ there.

Two families of tensors are the stars of the entire book:

1. **The $q$-dimensional wire between $a$ and $b$:**
   $$E_{ab}(q) = \sum_{j=1}^{q} (e_j)_a \otimes (e_j)_b.$$
   It transmits a $q$-valued label (i.e. $\log_2 q$ bits) between sites $a$ and $b$. If $a = b$, both indices sit at the same site, making $E_{aa}(q)$ a nonzero local vector at a single site (which is equivalent to the scalar $1$ and costs $0$).

2. **The shared-label diagonal on a nonempty finite set of sites $S$:**
   $$\Delta_S(q) = \sum_{j=1}^{q} \bigotimes_{s \in S} (e_j)_s.$$
   This tensor shares **one** $q$-valued label simultaneously among *all* sites in $S$. When $|S| = 2$, $\Delta_{\{a,b\}}(q) = E_{ab}(q)$. When $|S| = 1$, $\Delta_{\{a\}}(q)$ is just a nonzero vector at a single site.

### A Crucial Contrast: Shared Bit vs. Independent Wires

Before doing any advanced math, look at Figure 2 below (recreating Figure 1 of the paper). Place three sites $a, b, c$ at the vertices of a triangle of perimeter $P = \|a-b\| + \|b-c\| + \|c-a\|$:

![Shared bit vs. three independent wires on a triangle](../../figures/fig_0_1_triangle_comparison.png)

- **Left:** The shared-bit tensor $\Delta_{\{a,b,c\}}(2) = e_0 \otimes e_0 \otimes e_0 + e_1 \otimes e_1 \otimes e_1$ is supported on triples $(i, i, i)$. Remarkably, Theorem 1.1 proves that in *every* Euclidean spectral system, its price is forced to be **$P/2$** (half the perimeter)!
- **Right:** The tensor product of three independent edge wires $E_{ab}(2) \otimes E_{bc}(2) \otimes E_{ca}(2)$ carries three separate bits $(i, j, k)$ along the three edges. By additivity on tensor products, its price is **$P$** (the full perimeter).

> **CS Connection:** Notice what the right-hand tensor is! At vertex $a$ you have indices $(i, k)$; at vertex $b$ you have $(i, j)$; at vertex $c$ you have $(j, k)$. Summing over $(i, j, k)$ is literally the **$2 \times 2$ matrix multiplication tensor** $\langle 2, 2, 2 \rangle$: $\sum_{i,j,k} A_{ik} B_{kj} C_{ji}$! That is why this geometric framework directly attacks the matrix multiplication exponent!

---

## 3. Combining and Transforming Tensors

On a fixed set of sites $J$, we compare and combine tensors using four operations:

### 1. Local Restriction ($X \le Y$)
We write **$X \le Y$** if there exist linear maps $A_j: V_j \to W_j$ (one at each site $j \in J$, acting *independently* with no communication between sites) such that
$$X = \left(\bigotimes_{j \in J} A_j\right) Y.$$
Restriction is the algebraic notion of "free local post-processing." Contracting two legs that sit at the *same* site $j$ is a linear map at site $j$, so **local contraction is a restriction**!

### 2. Tensor Product ($X \otimes Y$)
Place $X$ and $Y$ side-by-side in parallel, grouping their vector spaces at each site $j \in J$ into $V_j \otimes V'_j$. In wire terms, $X \otimes Y$ simply runs the two tensor networks independently in parallel.

### 3. Direct Sum ($X \oplus Y$)
Place $X$ and $Y$ in **separate orthogonal blocks** at *every* site $j \in J$, inside $V_j \oplus V'_j$. Think of $X \oplus Y$ as "having both $X$ and $Y$ available in separate, non-interfering rooms at every party."

### 4. Ordinary Sum ($X + Y$)
If $X$ and $Y$ already live in the *same* vector spaces $\bigotimes_{j \in J} V_j$, we can add their coefficient arrays entry-by-entry to form $X + Y$.

> **Watch the Difference Between $\oplus$ and $+$!**  
> The ordinary sum $X + Y$ is **always a restriction of the direct sum $X \oplus Y$**:
> $$X + Y \le X \oplus Y.$$
> Why? At each site $j \in J$, apply the local map $A_j: V_j \oplus V_j \to V_j$ given by $(u, v) \mapsto u + v$. Because $X$ lives in the first block at every site and $Y$ lives in the second block at every site, applying $\bigotimes_j A_j$ to $X \oplus Y$ outputs $X + Y$!  
> However, $X + Y$ can be *much* smaller than $X \oplus Y$ (for example, $X + (-X) = 0$!).

### Looking Ahead: Trivalent Bit Networks
In Units 3 and 4, we will also work with **trivalent bit networks**—graphs where every edge is a binary wire ($q = 2$) and every vertex is a local tensor of degree at most $3$. Contracting all internal wires computes a tensor on the open (external) ports. Any Boolean circuit or RAM verifier can be compiled into a trivalent bit network!

---

## Exercises

1. **Triangle inequality preview:** Explicitly write down the local linear maps at sites $a, b, c$ that show $E_{ac}(2) \le E_{ab}(2) \otimes E_{bc}(2)$. *(Hint: at site $b$, contract the two incident binary indices with the bilinear form $\sum_{i=0}^1 e_i^* \otimes e_i^*$.)*
2. **Rank sandwich:** Let $T$ be a nonzero tensor on $J$ with tensor rank $R(T)$. Prove that $\Delta_J(1) \le T \le \Delta_J(R(T))$.
3. **Ordinary sum vs. direct sum:** Let $U = e_0 \otimes e_0$ and $V = e_1 \otimes e_1$ on two sites $\{a, b\}$. What are the matrix dimensions and ranks of $U \oplus V$ vs. $U + V$? What if instead $U = e_0 \otimes e_0$ and $V = -e_0 \otimes e_0$?
4. **Powers of diagonals:** Show that $\Delta_S(q_1) \otimes \Delta_S(q_2) \cong \Delta_S(q_1 q_2)$ (up to reordering basis labels at each site).
