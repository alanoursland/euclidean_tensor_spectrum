# Exercise Solutions — Unit 2: Mean Width & Hilbert Space

---

## Chapter 2.1: Copying a Common Label & Submodularity

### Exercise 1 (Local weights for $r = 3$)
When $g = h + v_2 + v_3 - 2v_1$:
$$(g - h)^2 = g^2 - 2hg + h^2 = g^2 - 2h(h + v_2 + v_3 - 2v_1) + h^2 = g^2 - h^2 - 2h v_2 - 2h v_3 + 4h v_1.$$
Local site assignment:
- Site $z$: $g^2$
- Site $1$: $-h^2 + 4h v_1$
- Site $2$: $-2h v_2$
- Site $3$: $-2h v_3$
Every term uses only indices available at a single site! $\blacksquare$

### Exercise 2 (Second quadratic degeneration identity)
Expand $\sum_{j=2}^r (v_j - v_1)^2$:
$$\sum_{j=2}^r (v_j^2 - 2v_1 v_j + v_1^2) = \sum_{j=2}^r v_j^2 - 2v_1 \underbrace{\sum_{j=2}^r v_j}_{=\,(r-1)v_1} + (r - 1)v_1^2 = \sum_{j=2}^r v_j^2 - (r - 1)v_1^2. \qquad \blacksquare$$

### Exercise 3 (Submodularity telescoping)
Let $A, B$ be finite with $I_0 = A \cap B \ne \emptyset$, and list $B \setminus A = \{z_1, \dots, z_m\}$. Put $I_t = I_0 \cup \{z_1, \dots, z_t\}$ and $A_t = A \cup \{z_1, \dots, z_t\}$ (so $I_t \subseteq A_t$, $I_m = B$, $A_m = A \cup B$). At each step $t$, $\Delta_{A_{t-1}}(2)$ already carries the common label on $I_{t-1}$, so Proposition 2.2 gives:
$$\delta(A_t) - \delta(A_{t-1}) \le \delta(I_t) - \delta(I_{t-1}).$$
Summing from $t = 1$ to $m$ telescopes to $\delta(A \cup B) - \delta(A) \le \delta(B) - \delta(A \cap B)$, i.e. $\delta(A \cup B) + \delta(A \cap B) \le \delta(A) + \delta(B)$. $\blacksquare$

---

## Chapter 2.2: The Mean-Width Law

### Exercise 1 (Mean width of unit $D$-cube)
Since $[0, 1]^D = [0, e_1] + \dots + [0, e_D]$ and $W$ is linear on Minkowski sums:
$$W([0, 1]^D) = \sum_{i=1}^D W([0, e_i]) = \sum_{i=1}^D \|e_i\| = D.$$
(For $D = 2$, $W([0, 1]^2) = 2 = \frac{1}{2}\cdot 4$; for $D = 3$, $W([0, 1]^3) = 3$!)

### Exercise 2 (Free copying inside $\operatorname{conv}(I)$)
If $z \in \operatorname{conv}(I)$, then $\operatorname{conv}(I \cup \{z\}) = \operatorname{conv}(I)$, so $W(I \cup \{z\}) = W(I)$. By Theorem 2.3 and Proposition 2.2, $H(T') \le H(T) + (W(I \cup \{z\}) - W(I))\log_2 q = H(T)$. Discarding the new copy at $z$ is a local restriction, giving $H(T) \le H(T')$, hence $H(T') = H(T)$. $\blacksquare$

### Exercise 3 (Verifying $T + (-T) = [0, e_1] + [0, e_2] + [0, e_3]$)
For $T = \operatorname{conv}\{0, u, v\}$:
- Pairwise differences $a - b$: $0$ (three times), $\pm u$, $\pm v$, $\pm(v - u)$ (6 nonzero vertices forming a centrally symmetric hexagon).
- Minkowski sum $[0, u] + [0, v - u] + [0, -v]$ has vertices given by subset sums of $\{u, v - u, -v\}$:
  - $\emptyset \mapsto 0$; $\{u\} \mapsto u$; $\{v - u\} \mapsto v - u$; $\{-v\} \mapsto -v$;
  - $\{u, v - u\} \mapsto v$; $\{u, -v\} \mapsto u - v$; $\{v - u, -v\} \mapsto -u$; $\{u, v - u, -v\} \mapsto 0$.
  The exact same 7 points ($0$ and the 6 vertices $\pm u, \pm v, \pm(v-u)$)! $\blacksquare$

---

## Chapter 2.3: From Finite Flats to Hilbert Space

### Exercise 1 (Lipschitz constant scaling with $N$)
For $A = G / \sqrt{N}$ and $A' = G' / \sqrt{N}$, the index-transport bound gives:
$$|f_x(G) - f_x(G')| \le \sum_{i=1}^r b_i \|(A - A') x_i\|_2 \le \sum_{i=1}^r b_i \|A - A'\|_F \|x_i\|_2 = \left(\frac{1}{\sqrt{N}} \sum_{i=1}^r b_i \|x_i\|_2\right) \|G - G'\|_F.$$
Thus $L = O(N^{-1/2})$, so by the Gaussian Poincaré inequality, $\operatorname{Var}(f_x(G)) \le \frac{\pi^2}{8} L^2 = O(N^{-1})$. $\blacksquare$

### Exercise 2 (SVD contraction as convex combination of sign matrices)
Write $0.5 = 0.75(+1) + 0.25(-1)$ and $0.2 = 0.6(+1) + 0.4(-1)$. Taking the product weights over all 4 sign choices:
$$\operatorname{diag}(0.5, 0.2) = 0.45\operatorname{diag}(1, 1) + 0.30\operatorname{diag}(1, -1) + 0.15\operatorname{diag}(-1, 1) + 0.10\operatorname{diag}(-1, -1).$$
All weights are nonnegative and sum to $0.45 + 0.30 + 0.15 + 0.10 = 1$. ✓

### Exercise 3 (First-order Taylor expansion for crossing sharpness)
For $z_+ = (t e_1 + u e_2)/a$ with $a = \sqrt{t^2 + u^2}$:
$$\|e_1 - \varepsilon z_+\| = \sqrt{1 - 2\varepsilon \langle e_1, z_+ \rangle + \varepsilon^2} = 1 - \varepsilon \frac{t}{a} + O(\varepsilon^2),$$
$$\|e_2 - \varepsilon z_+\| = 1 - \varepsilon \frac{u}{a} + O(\varepsilon^2).$$
Therefore $t\|e_1 - \varepsilon z_+\| + u\|e_2 - \varepsilon z_+\| = t + u - \varepsilon \frac{t^2 + u^2}{a} + O(\varepsilon^2) = t + u - \varepsilon a + O(\varepsilon^2)$. $\blacksquare$
