# Chapter 0.2: Strassen's Asymptotic Spectrum

> **Status:** `Skeleton / Pseudo-text`  
> **Prerequisites:** [Chapter 0.1](01-tensors-as-wires-and-networks.md), [Appendix B: Discrete Math & Asymptotics](../../appendices/B-discrete-math-asymptotics.md)  
> **Next:** [Chapter 0.3: Reading Guide & Visual Roadmap](03-reading-guide-and-roadmap.md)

---

## Learning Goals
- Understand what a **spectral point** $F$ is and why taking $\log_2 F(T)$ turns it into an additive **price** $H(T)$.
- See *why* naive geometric averages of matrix cut-ranks fail (the 4-corner square counterexample).
- Master the recurring **"power-and-log" trick** ($T^{\otimes n}$, then $\frac{1}{n}\log_2$) that washes out polynomial overhead.

---

## 1. The Algebraic Rules of a Spectral Point
- *[PSEUDO-TEXT]* Up to mutual restriction, tensors on $J$ form a commutative semiring where $\Delta_J(r)$ plays the role of the integer $r$.
- Define a **spectral point** $F$:
  1. $F(0) = 0$, $F(1) = 1$, $F(T) \ge 0$.
  2. Monotone under restriction: $X \le Y \implies F(X) \le F(Y)$.
  3. Multiplicative: $F(X \otimes Y) = F(X)F(Y)$.
  4. Additive: $F(X \oplus Y) = F(X) + F(Y)$.
- *[EXAMPLE]* Matrix rank across any fixed nontrivial cut $A \mid B$ of $J$ is a spectral point! Verify all four axioms in 3 lines.
- Define **price**: $H(T) = \log_2 F(T)$ (with $H(0) = -\infty$). Now tensor products *add* prices, and contracting wires gives $H(\text{output}) \le \sum H(\text{wires})$.

## 2. Why Naive Cut-Rank Averaging Fails (The 4-Corner Square)
- *[PSEUDO-TEXT]* If you only care about *wires*, integrating cut-ranks over random hyperplanes in $\mathbb{R}^d$ gives Euclidean distance for every wire and mean width for every $\Delta_S(2)$!
- *So what's the catch?* We need a single spectral point on **all** tensors, not just wires!
- *[WORKED COUNTEREXAMPLE — From `intro.tex`]* Put 4 sites at the corners of a square. Take the horizontal wire $U$ and vertical wire $V$, and cut by the horizontal and vertical midlines:
  - Cut ranks: $U \mapsto (2,1)$, $V \mapsto (1,2)$.
  - Geometric mean of cut ranks: $\sqrt{2}$ for $U$, $\sqrt{2}$ for $V$, but for $U \oplus V$ it is $\sqrt{3 \cdot 3} = 3 \ne 2\sqrt{2}$!
  - Even worse: the induced wire metric is a Hamming square, which violates the CAT(0) four-point inequality we will prove in Chapter 1.4!
- **[PLANNED FIGURE `fig_0_2_square_counterexample.png`]:** The 4-corner square with horizontal wire $U$, vertical wire $V$, and the two midline cuts showing why geometric mean breaks additivity.

## 3. Why Direct Sums Matter for Networks & The Power-and-Log Trick
- *[PSEUDO-TEXT]* Direct-sum additivity controls **ordinary sums** of $m$ alternative networks:
  $$H\!\left(\sum_{i=1}^m T_i\right) \le \max_i H(T_i) + \delta(S)\log_2 m.$$
- Introduce the **asymptotic / power-and-log trick**: if a construction for $T^{\otimes n}$ has an extra factor of $\operatorname{poly}(n)$ (say $m = (n+1)^D$ summands), taking $\frac{1}{n}\log_2$ makes $\frac{D\log_2(n+1)}{n} \to 0$! This single trick powers almost every proof in Part I.

## 4. Exercises (Planned)
1. Verify that matrix rank across a cut $A \mid B$ satisfies all four spectral point axioms.
2. Prove that for any spectral point $F$, $F(\Delta_J(r)) = r$ and $1 \le F(T) \le R(T)$ for any nonzero $T$ of rank $R(T)$.
3. Compute the cut-rank geometric mean on $U^{\otimes 2} \oplus V^{\otimes 2}$ in the 4-corner square and see how badly additivity fails.
