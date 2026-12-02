# Chapter 3.3: Borrowed Wires (Catalysts) & Tagged Permutations

> **Status:** `Draft`  
> **Source:** `catalysts.tex`  
> **Prerequisites:** [Chapter 3.1](01-field-transfer-and-cube-exclusion.md), [Appendix D.1](../../appendices/D-core-cs-theory-refresher.md)  
> **Next:** [Chapter 3.4: Adaptive Probing & Multidirectional Routing](04-adaptive-probing-and-routing.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- Work with **trivalent bit networks** and the **unique-witness principle** over any finite field $F$.
- Define the **tagged-permutation tensor** $\operatorname{Tag}(h, w)$.
- Understand **catalytic approximation with gap $D$** on an ordered Euclidean frame $\pm e_1, \dots, \pm e_k$, and prove the **Substitution Lemma (`lem:substitution`)**.

---

## 1. Trivalent Bit Networks & $\operatorname{Tag}(h, w)$

In Parts II and III, we measure computational size using **trivalent bit networks** over our finite field $F$:
- Every port carries a single binary index $\{0, 1\}$.
- Every wire equates two binary indices and sums over $\{0, 1\}$.
- Every local tensor (vertex) has degree at most $3$.
- The **size** of a network counts all local tensors and wires (including one wire per open port).

As noted in [Appendix D.1](../../appendices/D-core-cs-theory-refresher.md#d1-boolean-circuits-trivalent-networks-and-unique-witnesses), any bounded-arity Boolean gate, bit-copy fan-out, or deterministic verification circuit with **unique witnesses** compiles into an exact trivalent bit network over $F$ with constant overhead!

The central routing primitive we need to approximate cheaply is the **tagged permutation**:

> **Definition 3.4 (Tagged Permutation — `def:tag`):**  
> For integers $h, w \ge 1$, put $n = 2^h$. The tensor **$\operatorname{Tag}(h, w)$** has two sets of open ports:
> 1. An ordered list $(p_a)_{a=0}^{n-1}$ of $n$ payloads, each $w$ bits wide, and
> 2. A list $((a_i, q_i))_{i=0}^{n-1}$ of $n$ records, each having an $h$-bit **address (tag)** $a_i$ and a $w$-bit payload $q_i$.
>
> The tensor entry is **$1$** if and only if $(a_0, \dots, a_{n-1})$ is a **permutation** of $\{0, \dots, n-1\}$ and $q_i = p_{a_i}$ for every $i$; all other entries are **$0$**.

Notice the port count of $\operatorname{Tag}(h, h)$: there are $n h$ bits for $(p_a)$, $n h$ bits for $(a_i)$, and $n h$ bits for $(q_i)$—**$3nh = 3 \cdot 2^h h$ open bits in total**. An exact AKS sorting network computes $\operatorname{Tag}(h, h)$ in size $O(n h^2) = O(2^h h^2)$. In Chapter 3.5, we will show that under a maximal flat dimension $k$, $\operatorname{Tag}(h, h)$ can be *catalytically approximated* in size **$O(2^h h^{1 + r})$ for arbitrarily small $r > 0$**—nearly matching the bare port count!

---

## 2. Borrowed Wires (Catalysts) & Gap $D$

How do we define "approximating a tensor $f$" over a finite field $F$ (where there is no standard $\ell_2$ error norm)? **Using spectral prices on a $k$-dimensional Euclidean frame!**

Let $e_1, \dots, e_k$ be the standard basis vectors of $\mathbb{R}^k$. Suppose a network $X$ has:
- **Data ports** placed at the origin $0 \in \mathbb{R}^k$, and
- **$b_j$ pairs of catalyst ports** for each direction $j \in \{1, \dots, k\}$, with one port of each pair at $-e_j$ and the other at $+e_j$.

Write $I_X$ for the tensor product of identity wires connecting each $-e_j$ port to its partner at $+e_j$. Since each pair has Euclidean distance $2$, the exact price of returning all borrowed wires is
$$h_X = H(I_X) = 2 \sum_{j=1}^k b_j.$$

![Catalytic approximation on an ordered Euclidean frame](../../figures/fig_3_3_catalyst_frame.png)

> **Definition 3.5 (Catalytic Approximation with Gap $D$):**  
> We say that $X$ **approximates** a data tensor $f$ with **gap $D$** if
> $$H\bigl(X - f \otimes I_X\bigr) \le h_X - D$$
> for **every** isometric placement of the ordered frame $\{0, \pm e_1, \dots, \pm e_k\}$ induced by a spectral $k$-flat over $F$ (inside any spectral space over $F$).

**Why is this definition so powerful?**
1. **Translation, rotation, and dilation invariance:** Because it holds for *every* isometric spectral $k$-flat placement, shifting/rotating the frame preserves the bound, and dilating by $R$ scales both $h_X$ and $D$ by $R$.
2. **Uniqueness once $D > 0$:** A tensor $X$ cannot approximate *two* distinct scalar multiples $\alpha I_X$ and $\beta I_X$ ($\alpha \ne \beta$) with large gap $D$, because their difference $(\alpha - \beta) I_X$ has the **full price $h_X$**! (This exact observation delivers the final blow in Chapter 4.4!)
3. **Exposed ports vs. pointwise pins:** Sometimes we only require the gap bound after fixing certain designated **pins** to concrete bit values. Exposing $p$ such pins costs at most $2kp$ in gap (sum over all $2^p$ pin assignments using the ordinary-sum bound; the star through $0$ to all $2k$ catalyst sites bounds the summation scale $\delta$ by $2k$!).

---

## 3. The Substitution Lemma (`lem:substitution`)

Suppose we have a big contraction (circuit) that uses $m$ exact gates $f_1, \dots, f_m$, and we replace each gate $f_i$ by a catalytic approximation $X_i$ with gap $D_i$ (keeping all new catalyst pairs open). How much gap do we keep?

> **Lemma 3.6 (Substitution — `lem:substitution`):**  
> Suppose a contraction approximates $g$ with gap $D$ using $m$ exact data tensors $f_1, \dots, f_m$. Replacing each $f_i$ by an approximation $X_i$ of gap $D_i \ge 0$ (keeping all new catalyst pairs open) yields an approximation to $g$ with gap at least:
> $$\min(D, D_1, \dots, D_m) - 2km.$$

### Proof (4 Lines!)
Write each $X_i = (f_i \otimes I_{X_i}) + E_i$, where $E_i = X_i - f_i \otimes I_{X_i}$ is the error tensor of gate $i$. Expand the substituted contraction multilinearly into $2^m$ terms!
- The term with **zero** errors is the original contraction tensored with $\bigotimes_i I_{X_i}$; subtracting $g \otimes I_{\text{all}}$ saves $D$ relative to the combined through-price $h_{\text{all}}$.
- Any term with **at least one** error $E_i$ carries out the old contraction at the origin $0$ while placing each $E_i$'s catalyst ports at $\pm e_j$ (saving $D_i$!) and moving the old exterior catalyst bits from $0$ to $\pm e_j$ (costing $1$ per bit = exact old through-budget!). Thus every error term lies at least $\min(D, D_1, \dots, D_m)$ below $h_{\text{all}}$!
- There are at most $2^m$ terms in the ordinary sum, and the star scale is $\le 2k$, so the ordinary-sum bound adds at most $2k \log_2(2^m) = 2km$! $\blacksquare$

---

## Exercises

1. **Port count of $\operatorname{Tag}(h, w)$:** Verify that $\operatorname{Tag}(h, w)$ has $2^h(2w + h)$ open bit ports. For $w = h$, confirm this is $3 \cdot 2^h h$.
2. **Pin-exposing cost:** Suppose $X$ approximates $f$ with gap $D$ pointwise for every assignment to $p$ pins. Using the ordinary-sum bound on $2^p$ conditional tensors and the star bound $\delta(\{0, \pm e_1, \dots, \pm e_k\}) \le 2k$, prove that $X$ approximates $f$ with *exposed* pins and gap at least $D - 2kp$.
