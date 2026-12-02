# Chapter 3.3: Borrowed Wires (Catalysts) & Tagged Permutations

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `catalysts.tex`  
> **Prerequisites:** [Chapter 3.1](01-field-transfer-and-cube-exclusion.md), [Appendix D](../../appendices/D-core-cs-theory-refresher.md)  
> **Next:** [Chapter 3.4: Adaptive Probing & Multidirectional Routing](04-adaptive-probing-and-routing.md)

---

## Learning Goals
- Understand **trivalent bit networks** and how deterministic Boolean verifications compile into exact tensor networks over any field $F$ (when each accepting input has a unique witness).
- Define the **tagged-permutation tensor** $\operatorname{Tag}(h, w)$.
- Master **catalytic approximation with gap $D$** on an ordered Euclidean frame $\pm e_1, \dots, \pm e_k$, and prove the **Substitution Lemma**.

---

## 1. Trivalent Bit Networks & $\operatorname{Tag}(h, w)$
- *[PSEUDO-TEXT]* Trivalent networks: degree $\le 3$ local tensors, binary wires, size = tensors + wires (including open ports).
- Unique-witness principle: if a deterministic verification checks a relation with exactly one witness per valid input, summing over internal bits gives the exact indicator tensor over *every* field (even characteristic $p$!).
- Define $\operatorname{Tag}(h, w)$: $n = 2^h$ payloads $(p_a)$ and $n$ tagged records $((a_i, q_i))$; entry is $1$ iff $a_i$ is a permutation of $\{0,\dots,n-1\}$ and $q_i = p_{a_i}$, else $0$.

## 2. Catalysts (Borrowed Wires) & Approximation Gap $D$
- *[PSEUDO-TEXT]* Place data ports at the origin $0 \in \mathbb{R}^k$ and $b_j$ pairs of **catalyst** ports at $-e_j$ and $+e_j$. Let $I_X$ be the identity wire product on all catalyst pairs, with through-price $h_X = 2\sum b_j$.
- $X$ **approximates $f$ with gap $D$** if on *every* isometric spectral $k$-flat frame:
  $$H(X - f \otimes I_X) \le h_X - D.$$
- Explain **exposed ports** vs. **pointwise pins** (exposing $p$ pins costs at most $2kp$ in gap).
- **[PLANNED FIGURE `fig_3_3_catalyst_frame.png`]:** 2D/3D ordered frame showing data ports at the origin $0$ and borrowed catalyst wire pairs running between $-e_j$ and $+e_j$.

## 3. The Substitution Lemma (`lem:substitution`)
- *[PSEUDO-TEXT]* Replacing $m$ exact gates $f_i$ by catalytic approximations $X_i$ (gap $D_i$) yields gap at least $\min(D, D_1, \dots, D_m) - 2km$.
- *Proof:* Expand multilinearly into $2^m$ error combinations; every term with $\ge 1$ error saves at least $\min D_i$, and the ordinary-sum bound costs at most $2km$!
