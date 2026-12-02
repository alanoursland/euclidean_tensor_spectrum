# Chapter 4.1: Motifs and Wire-Network Compression

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `compressor.tex` (& `compressor-appendix.tex`)  
> **Prerequisites:** [Chapter 1.4](../01-spectral-geometry/04-crossing-wires-and-cat0.md), [Chapter 3.2](../03-cube-exclusion-routing/02-port-graphs-nonlinear-expanders.md)  
> **Next:** [Chapter 4.2: Exact Descent with Tagged-Permutation Gates](02-exact-descent-with-tag-gates.md)

---

## Learning Goals
- Understand **Theorem `thm:conversion`**: any quadratic metric inequality $\sum_{e\in D} p_e d_e^2 \le H \sum_{e\in S} q_e d_e^2$ across all spectral points compiles into an exact ordinary-sum wire-replacement identity with quadratic width bound $\|c_\alpha\|_q^2 \le H'\|b\|_p^2 + O(1)$.
- Follow the **6-party CAT(0) motif** (`lem:motif`) achieving factor $31/16 < 2$, so choosing the better of two layouts shrinks wire energy by $H'/2 < 1$!
- See how iterating motif replacement + **port-graph degree refresh** compresses total wire width by $2^{-T}$ (`thm:compressor`).

---

## 1. Compiling Metric Inequalities into Exact Wire Identities (`thm:conversion`)
- *[PSEUDO-TEXT]* Weighted Cauchy–Schwarz turns the quadratic metric inequality into a strict linear price inequality $\sum z_e d_e < R (\sum q_e d_e^2)^{1/2} = \max_{\|w\|_q \le R} \sum w_e d_e$.
- Compactness + Strassen's strict spectral comparison gives a fixed base identity; scaling up by $u$ copies and grouping sequences by total supply payload $v$ keeps the selector overhead tiny and explicitly computable!

## 2. The 6-Party Energy-Saving Motif (`lem:motif`)
- *[PSEUDO-TEXT]* Six parties $A, B, C, D, M, N$; demands $AB$ (mass $1/3$) and $CD$ (mass $1$); two symmetric supply groups $G_1 = \{AC, AM, CM, DN\}$ and $G_2 = \{BC, BN, CN, DM\}$.
- Pure CAT(0) algebra (midpoint inequality + Busemann convexity + weighted Cauchy–Schwarz) proves the total factor is $31/16 < 2$!
- **Two layouts:** Layout 1 contracts $G_1$ locally and pays only $G_2$; Layout 2 contracts $G_2$ locally and pays only $G_1$. Whichever has smaller supply energy pays at most **half** $\implies$ factor $H'/2 < 1$!
- **[PLANNED FIGURE `fig_4_1_six_party_motif.png`]:** Recreation of Paper Figure 4 (the 6-party supply graph and its two contracted layouts).

## 3. Iterated Wire Compression (`thm:compressor`)
- *[PSEUDO-TEXT]* High-level tour of how a compression block works:
  1. Shrink wire energy via the 6-party motif across paired vertices.
  2. When vertices pack together and degree grows, apply `thm:conversion` to a **port graph** (Chapter 3.2) to restore bounded degree $d_0$!
  3. After $T$ blocks, surviving internal wire width in every summand is at most $2^{-T}$ times the initial energy scale.
