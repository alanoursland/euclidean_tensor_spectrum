# Chapter 1.1: The Calculus of Spectral Prices

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `prices.tex` (§1)  
> **Prerequisites:** [Chapter 0.2](../00-foundations/02-strassens-asymptotic-spectrum.md), [Appendix E.2](../../appendices/E-math-toolboxes.md)  
> **Next:** [Chapter 1.2: Strassen's Comparison & Geodesic Extension](02-strassen-comparison-and-geodesics.md)

---

## Learning Goals
- Derive a **pseudometric** $d(a,b) = H(E_{ab}(2))$ from any spectral point.
- Prove the **spanning-tree bound**, **index transport (Lipschitz) bound**, **subset normalization**, and **ordinary-sum bound**.
- Understand the **Zariski closure lemma** and **limits of spectral spaces** (metric completion & pointed ultralimits).

---

## 1. Wire Distances Form a Pseudometric
- *[PSEUDO-TEXT]* Define $\delta(S) = H(\Delta_S(2))$ and $d(a,b) = H(E_{ab}(2))$.
- Show $H(\Delta_S(q)) = \delta(S)\log_2 q$ by comparing powers of $q$ with powers of $2$.
- **Triangle inequality:** Contracting $E_{ab}(2) \otimes E_{bc}(2)$ at $b$ gives $E_{ac}(2)$, so $d(a,c) \le d(a,b) + d(b,c)$.
- **Spanning-tree bound:** $\operatorname{diam}(S) \le \delta(S) \le \sum_{ab \in \text{tree}} d(a,b)$.
- **Transport / Lipschitz bound:** Moving index $i$ (dim $q_i$) from $x_i$ to $y_i$ costs at most $\sum_i d(x_i, y_i) \log_2 q_i$. Therefore distance-zero sites can be merged!

## 2. Spectral Spaces & Subset Normalization
- *[PSEUDO-TEXT]* Define a **spectral space**: a metric space with compatible prices $H(T;x) = \delta(S)\log_2 F_S(T)$ on every finite subset $S$ of positive diameter.
- **Subset normalization proof:** Show why $G^{1/e}$ (where $e = \delta(S)$) is additive on $S$ by expanding $(U \oplus V)^{\otimes n}$ into binomial blocks $U^{\otimes j} V^{\otimes(n-j)} \Delta_S(\binom{n}{j})$ and taking $1/(en)$-th powers as $n \to \infty$.

## 3. Ordinary Sums & Zariski Closure
- *[PSEUDO-TEXT]* Prove the **ordinary-sum bound**:
  $$H\!\left(\sum_i T_i\right) \le \delta(S)\log_2 \sum_i 2^{H(T_i)/\delta(S)} \le \max_i H(T_i) + \delta(S)\log_2 \#\{i\}.$$
- **Zariski Closure Lemma (`lem:spectral-closure`):** If $H(U; x) \le B$ on a set $\mathcal{A}$, it holds on its Zariski closure!
  - *Key idea:* $U \mapsto U^{\otimes n}$ spans a space of dimension $\le \binom{n+D-1}{D-1} = \operatorname{poly}(n)$; express $T^{\otimes n}$ as an ordinary sum of $\operatorname{poly}(n)$ powers from $\mathcal{A}$, apply the ordinary-sum bound, and divide by $n$.

## 4. Limits of Spectral Spaces
- *[PSEUDO-TEXT]* Show that both **metric completion** and **pointed metric ultralimits** (possibly rescaled) preserve all spectral-space axioms, using the Lipschitz transport bound and spanning-tree scale bounds.

## 5. Exercises (Planned)
1. Compute $\delta(S)$ and $d(a,b)$ for a single cut-rank spectral point.
2. Prove the spanning-tree upper bound on $\delta(S)$ by writing the explicit local equality maps at each tree vertex.
3. Explain why the Zariski closure lemma fails if you don't take tensor powers $T^{\otimes n}$.
