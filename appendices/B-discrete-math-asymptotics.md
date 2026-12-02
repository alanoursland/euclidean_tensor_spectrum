# Appendix B: Discrete Math & Asymptotics Refresher

> **Status:** `Draft`  
> **Tier:** 1 (Baseline Refresher) — *Only the exact discrete math and asymptotics used in this book.*

---

## B.1 Asymptotic Notation & Subpolynomial Envelopes

Throughout this book, all logarithms are base $2$ ($\log x = \log_2 x$) unless stated otherwise, because tensor dimensions measure **bits** ($\log_2(2^h) = h$).

Standard asymptotic notation as a parameter ($n$, $h$, or $V = 2^w$) tends to $\infty$:
- $f = O(g)$: $|f| \le C g$ for a constant $C$ and all sufficiently large inputs.
- $f = \Omega(g)$: $f \ge c g$ for a constant $c > 0$.
- $f = \Theta(g)$ (or $f \asymp g$): both $O(g)$ and $\Omega(g)$.
- $f = o(g)$: $f / g \to 0$.
- $f = \omega(g)$: $f / g \to \infty$.
- $\operatorname{polylog}(h)$: bounded by $(\log h)^C$ for some constant $C$.

**Subpolynomial envelopes (heavily used in Units 3–4):**
When $V = 2^w$ (so $w = \log_2 V$), you will frequently see:
- $q = V^{o(1)}$: means $\log_2 q = o(w)$—for example, $q = 2^{\sqrt{w}}$ or $q = 2^{O((\log w)^2)}$ or $q = w^{A'}$. Any fixed power of $w = \log_2 V$ is $V^{o(1)}$!
- $D = V^{1 - o(1)}$: means $D \ge V / V^{o(1)}$—for example, $V / 2^{C\sqrt{w}}$. Notice that $V^{1-o(1)}$ beats $V^{o(1)}$ by an enormous margin!

---

## B.2 The "Power-and-Log" Trick ($\frac{1}{n}\log_2$)

This is the single most important algebraic trick in Strassen's asymptotic spectrum. Suppose you want to bound $H(T) = \log_2 F(T)$, and you prove that for every $n \ge 1$, the $n$-th tensor power $T^{\otimes n}$ satisfies:
$$H(T^{\otimes n}) \le n B + C \log_2(n + 1).$$
Because $H(T^{\otimes n}) = n H(T)$, dividing both sides by $n$ gives:
$$H(T) \le B + \frac{C \log_2(n+1)}{n} \xrightarrow{n \to \infty} B.$$

> **Takeaway:** Any **polynomial** overhead in $n$ (such as summing $(n+1)^D$ terms, or taking a binomial block $\binom{n}{j}$, or interpolating a polynomial of degree $O(q^n)$) **completely vanishes** once you divide by $n$ and let $n \to \infty$!

---

## B.3 Binomial Coefficients & Two Counting Bounds

Two specific binomial facts appear directly in Part I:

1. **Monomial dimension bound (Zariski Closure Lemma, Chapter 1.1):**
   The number of degree-$n$ monomials in $D$ variables is
   $$\binom{n + D - 1}{D - 1} \le (n + 1)^D.$$
   For fixed $D$, this grows polynomially in $n$, so $\frac{1}{n}\log_2 \binom{n+D-1}{D-1} \to 0$.

2. **Tunable adjacent binomial ratios (Exterior Algebra, Chapter 1.3):**
   Let $R = \binom{Q}{b}$ and $R_\pm = \binom{Q}{b \pm 1}$. The exact ratios are:
   $$\frac{R_+}{R} = \frac{Q - b}{b + 1}, \qquad \frac{R_-}{R} = \frac{b}{Q - b + 1}.$$
   For any target slope $s \in (0, 1]$, choosing $b = \lfloor Q^{1-s} \rfloor$ gives $Q - b \sim Q$ and $b + 1 \sim Q^{1-s}$, so:
   $$\frac{R_+}{R} = Q^{s + o(1)}, \qquad \frac{R_-}{R} = Q^{-s + o(1)} \qquad \text{as } Q \to \infty.$$
   (For $s < 0$, swap $b \leftrightarrow Q - b$; for $s = 0$, take $b = \lfloor Q/2 \rfloor$.) This lets us "dial" the exact wire-cost ratio needed for geodesic convexity!

---

## B.4 Graphs, Spanning Trees, and Stochastic Matrices

- **Spanning tree:** A connected, acyclic subgraph reaching every vertex of a finite set $S$ (has $|S| - 1$ edges). Contracting binary wires along any spanning tree of $S$ constructs the shared label $\Delta_S(2)$, giving $\delta(S) \le \sum_{e \in \text{tree}} d(e)$.
- **Regular multigraphs & symmetric stochastic matrices (Chapter 3.2):** A $d$-regular undirected multigraph on vertex set $V$ has normalized adjacency matrix $G_{ij} = \frac{\#\{\text{edges } i\text{--}j\}}{d}$, which is symmetric ($G_{ij} = G_{ji}$) and stochastic ($\sum_j G_{ij} = 1$).
  - A **nonlinear Poincaré inequality** $\mathcal{V}(x) \le \gamma \mathcal{E}_G(x)$ says the average squared distance between *all* pairs of vertices is controlled by $\gamma$ times the average squared distance along *edges* of $G$. For Euclidean targets this is the classical spectral gap of an expander graph; in Chapter 3.2 we need it for *all* CAT(0) spectral spaces!

---

## B.5 Proof Patterns Used Repeatedly
- **Dyadic rounding:** Padding list lengths or block sizes up to the next power of two ($2^{\lceil \log_2 l \rceil} \in [l, 2l)$) changes sizes by at most a factor of $2$ and keeps binary addresses clean.
- **Strong induction on address length $h$:** Used in Chapter 3.5 to prove the tagged-permutation overhead exponent $r_* = 0$.
- **Proof by contradiction via maximality:** In Parts II–III, assuming Theorem 1.2 fails gives a finite prime field $F$ with a *largest* flat dimension $k \ge 1$, from which we derive an impossible speedup.
