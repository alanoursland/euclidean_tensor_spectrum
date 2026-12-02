# Appendix B: Discrete Math & Asymptotics Refresher

> **Status:** `Skeleton / Pseudo-text`  
> **Tier:** 1 (True Baseline Refresher)

---

## Scope (Only What This Book Uses)
1. **Asymptotic Notation:** $O(\cdot)$, $\Omega(\cdot)$, $\Theta(\cdot)$, $o(\cdot)$, $\omega(\cdot)$, $\operatorname{polylog}(h)$, and $V^{1-o(1)}$ / $V^{o(1)}$ envelopes (heavily used in Units 3–4).
2. **Logarithms Base 2 & Bits:** Why all logs are $\log_2$, why $\log_2(2^h) = h$, and how $\frac{1}{n}\log_2$ kills polynomial factors.
3. **Binomial Coefficients & Monomial Counting:**
   - $\binom{n}{k} \le 2^n$ and the ratio trick $\binom{Q}{b \pm 1}/\binom{Q}{b} = Q^{\pm s + o(1)}$ (used in Chapter 1.3!).
   - Monomial count $\binom{n+D-1}{D-1} \le (n+1)^D$ (used in the Zariski closure lemma!).
4. **Graphs, Trees, and Regular Multigraphs:** Spanning trees, adjacency matrices, symmetric stochastic matrices, and bounded-degree graphs.
5. **Proof Patterns Used Repeatedly:** Induction (including strong induction on address length $h$), proof by contradiction, and dyadic rounding/padding to powers of two.
