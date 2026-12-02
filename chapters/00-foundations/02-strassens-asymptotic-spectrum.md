# Chapter 0.2: Strassen's Asymptotic Spectrum

> **Status:** `Draft`  
> **Prerequisites:** [Chapter 0.1](01-tensors-as-wires-and-networks.md), [Appendix B: Discrete Math & Asymptotics](../../appendices/B-discrete-math-asymptotics.md)  
> **Next:** [Chapter 0.3: Reading Guide & Visual Roadmap](03-reading-guide-and-roadmap.md)

---

## Learning Goals
By the end of this chapter, you will understand:
- The four axioms of a **Strassen spectral point** $F$ and its logarithmic **price** $H(T) = \log_2 F(T)$.
- **Why** naive geometric averages of matrix cut-ranks fail (the 4-corner square counterexample).
- Why direct-sum additivity is essential for bounding **networks with alternatives**, and how the **"power-and-log" trick** eliminates polynomial overhead.

---

## 1. The Algebraic Rules of a Spectral Point

Up to mutual restriction ($X \le Y$ and $Y \le X$), tensors on a fixed finite set of sites $J$ ($|J| \ge 2$) form a **commutative semiring** under $\oplus$ (addition) and $\otimes$ (multiplication):
- The zero element is the zero tensor $0$.
- The unit element $1$ is the rank-1 tensor $\Delta_J(1) = \bigotimes_{j \in J} e_1$.
- The integer $r \ge 1$ is the diagonal tensor $\Delta_J(r) = \underbrace{1 \oplus \dots \oplus 1}_{r\text{ times}}$.

In 1988, Volker Strassen introduced the **asymptotic spectrum** of tensors to study asymptotic tensor transformations (motivated by fast matrix multiplication). A **spectral point** on $J$ is a monotone semiring homomorphism into $\mathbb{R}_{\ge 0}$:

> **Definition (Spectral Point & Price):**  
> A **spectral point** $F$ assigns a nonnegative real number $F(T) \ge 0$ to every tensor $T$ on $J$ such that:
> 1. **Normalization:** $F(0) = 0$ and $F(1) = 1$.
> 2. **Monotonicity:** If $X \le Y$, then $F(X) \le F(Y)$.
> 3. **Multiplicativity:** $F(X \otimes Y) = F(X) F(Y)$.
> 4. **Additivity:** $F(X \oplus Y) = F(X) + F(Y)$.
>
> For any nonzero tensor $T$, we call $H(T) = \log_2 F(T)$ its **price** (setting $H(0) = -\infty$).

Notice two immediate consequences of these four axioms:
- $F(\Delta_J(r)) = F(1 \oplus \dots \oplus 1) = r$, so $H(\Delta_J(r)) = \log_2 r$.
- Since $1 \le T \le \Delta_J(R(T))$ for any nonzero tensor $T$ of rank $R(T)$ (Chapter 0.1, Exercise 2), we always have
  $$1 \le F(T) \le R(T) \qquad \text{and} \qquad 0 \le H(T) \le \log_2 R(T).$$
- In price language, tensor products **add** prices ($H(X \otimes Y) = H(X) + H(Y)$), and contracting a network of wires produces a tensor whose price is at most the sum of its wire prices!

### Our First Example: Flattening Rank
As we saw in [Appendix A.4](../../appendices/A-linear-algebra-refresher.md#a4-flattening-a-tensor-into-a-matrix), for any fixed nontrivial partition (cut) $J = A \sqcup B$, the matrix rank across that cut is a spectral point!
- A binary wire $E_{uv}(2)$ has flattening rank $2$ (price $1$) if the cut separates $u$ and $v$, and rank $1$ (price $0$) otherwise.

---

## 2. Why Naive Cut-Rank Averaging Fails

At first glance, building a Euclidean price system looks deceptively easy! Take a set of sites in $\mathbb{R}^d$ and average the log flattening rank over uniformly random **hyperplane cuts**:
- For any two sites $u, v$, the probability that a random hyperplane separates $u$ and $v$ is proportional to $\|u - v\|$!
- For any finite set $S$, the set of hyperplanes separating $S$ in a fixed direction $u$ has length equal to the projected width of $S$, so integrating over all directions recovers the **mean width** $W(S)$!

**So why didn't the paper end on page 1?**

Because averaging $\log_2 F_i(T)$ over multiple spectral points $F_1, F_2, \dots$ corresponds to taking their **geometric mean** $\prod_i F_i(T)^{w_i}$. A geometric mean of spectral points stays monotone and multiplicative—**but it destroys direct-sum additivity!**

### The 4-Corner Square Counterexample

Place four sites at the corners of a square, and consider the two midline cuts: the vertical cut $C_V$ and the horizontal cut $C_H$. Let $U$ be a horizontal binary wire across the top edge, and $V$ be a vertical binary wire down the left edge.

![Why naive cut-rank averaging fails direct-sum additivity](../../figures/fig_0_2_square_counterexample.png)

- Across $(C_V, C_H)$, wire $U$ has flattening ranks $(2, 1)$, so its geometric mean is $G(U) = \sqrt{2 \cdot 1} = \sqrt{2}$.
- Wire $V$ has flattening ranks $(1, 2)$, so its geometric mean is $G(V) = \sqrt{1 \cdot 2} = \sqrt{2}$.
- Now take their **direct sum** $U \oplus V$. On each individual cut, matrix rank *is* additive, so the cut ranks of $U \oplus V$ are $(2+1, 1+2) = (3, 3)$!
- Thus the geometric mean gives $G(U \oplus V) = \sqrt{3 \cdot 3} = 3$, whereas additivity requires
  $$G(U) + G(V) = \sqrt{2} + \sqrt{2} = 2\sqrt{2} \approx 2.828 < 3!$$

Even worse: the distance metric induced on the 4 corners by averaging these two cuts is a rescaled **Hamming square** (side lengths $1/2$, diagonals $1$), which violates the CAT(0) quadrilateral inequality $d_{AC}^2 + d_{BD}^2 \le d_{AB}^2 + d_{BC}^2 + d_{CD}^2 + d_{DA}^2$ ($1 + 1 = 2 > 4 \cdot \frac{1}{4} = 1$!). We will prove in Chapter 1.4 that *no* genuine spectral point can realize a Hamming square!

---

## 3. Why Direct Sums Matter for Networks & The Power-and-Log Trick

Why do we care so much about direct-sum additivity? Because in computer science, **networks branch over alternatives**!

Suppose a tensor $T$ is expressed as an **ordinary sum** of $m$ different tensor networks $T = \sum_{i=1}^m T_i$ sharing the same output sites $S$ (even if each $T_i$ uses completely different internal/auxiliary sites!). Because $T_1 + \dots + T_m \le T_1 \oplus \dots \oplus T_m$ on $S$, a genuine spectral point $F_S$ (with price scale $\delta(S)$) immediately gives the **ordinary-sum bound**:
$$H\!\left(\sum_{i=1}^m T_i\right) \le \max_{1 \le i \le m} H(T_i) + \delta(S)\log_2 m.$$
Without direct-sum additivity, you would have *zero* control over sums of alternative wirings!

### The Power-and-Log Trick (Preview)
Look at that extra term $+\,\delta(S)\log_2 m$. Whenever we apply a construction to the $n$-th tensor power $T^{\otimes n}$ and the number of alternatives $m(n)$ grows only **polynomially** in $n$ (say $m(n) \le (n+1)^D$), we get:
$$n H(T) = H(T^{\otimes n}) \le n B + \delta(S) \cdot D \log_2(n+1).$$
Dividing by $n$ and letting $n \to \infty$ kills the $\frac{\log_2(n+1)}{n}$ term completely, leaving the sharp bound $H(T) \le B$! You will see this exact engine running in nearly every chapter of Units 1 and 2.

---

## Exercises

1. **Axiom check:** Verify that for any nontrivial cut $A \mid B$ of $J$, the flattening rank $F_{A\mid B}(T)$ satisfies all four spectral point axioms.
2. **Worse and worse:** In the 4-corner square counterexample, compute the geometric mean $G(U^{\otimes k} \oplus V^{\otimes k})$ versus $G(U^{\otimes k}) + G(V^{\otimes k})$ for $k = 2, 3$. What is the ratio as $k \to \infty$?
3. **Ordinary sum bound:** Starting from $F_S(T_1 + \dots + T_m) \le F_S(T_1) + \dots + F_S(T_m)$ and $H(T) = \delta(S)\log_2 F_S(T)$, derive the exact two-step inequality:
   $$H\!\left(\sum_{i=1}^m T_i\right) \le \delta(S)\log_2\!\left(\sum_{i=1}^m 2^{H(T_i)/\delta(S)}\right) \le \max_i H(T_i) + \delta(S)\log_2 m.$$
