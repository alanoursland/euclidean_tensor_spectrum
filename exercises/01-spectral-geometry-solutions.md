# Exercise Solutions — Unit 1: From Algebra to Nonpositive Curvature

---

## Chapter 1.1: The Calculus of Spectral Prices

### Exercise 1 (Cut-rank pseudometric)
For a flattening rank across a nontrivial cut $A \mid B$:
- $d(a, b) = 1$ if $a$ and $b$ lie on **opposite** sides of the cut, and $d(a, b) = 0$ if they lie on the **same** side.
- $\delta(S) = 1$ if $S$ intersects **both** $A$ and $B$ (so $\Delta_S(2)$ flattens to a rank-$2$ diagonal matrix), and $\delta(S) = 0$ if $S \subseteq A$ or $S \subseteq B$.

### Exercise 2 (Spanning-tree degree-3 equality map)
At a degree-$3$ vertex $v \in S$ with three incident binary wire spaces $k^2 \otimes k^2 \otimes k^2$, define $A_v: k^2 \otimes k^2 \otimes k^2 \to k^2$ by:
$$A_v(e_i \otimes e_j \otimes e_l) = \begin{cases} e_i & \text{if } i = j = l, \\ 0 & \text{otherwise.} \end{cases}$$
(If $v \notin S$ is an auxiliary Steiner vertex, replace the output $e_i$ by the scalar $1 \in k^1$.) Applying this local map at every vertex of the spanning tree equates all edge labels to a single common bit $i \in \{0, 1\}$, yielding $\Delta_S(2)$. $\blacksquare$

### Exercise 3 (Why $T^{\otimes n}$ is essential for Zariski closure)
Let $\mathcal{A} = \{M \in k^{2 \times 2} : \det(M) = 0\}$ (all matrices of rank $\le 1$). Since $\det(M) = 0$ is a polynomial equation, $\mathcal{A}$ is already Zariski-closed, and every $M \in \mathcal{A}$ has rank $\le 1$ ($H(M) \le 0$). By contrast, the **linear span** of $\mathcal{A}$ is all of $k^{2 \times 2}$, which includes $I_2$ (rank $2$, $H(I_2) = 1 > 0$). Why didn't the Zariski Closure Lemma force $H(I_2) \le 0$? Because for $I_2$, $I_2^{\otimes n}$ is **not** in the linear span of $\{M^{\otimes n} : M \in \mathcal{A}\}$ (since $\det(M) = 0$ cuts out a polynomial equation of degree $2$ that vanishes on $\mathcal{A}$ but not on $I_2$!).

---

## Chapter 1.2: Strassen's Comparison & Geodesic Extension

### Exercise 1 (Covector bound check)
The tensor $E_{pa}(2)^u E_{pb}(2)^v = \sum_{x \in \{0,1\}^u} \sum_{y \in \{0,1\}^v} (e_x)_a \otimes (e_x \otimes e_y)_p \otimes (e_y)_b$. Contracting at $p$ with any covector $\xi \in (k^{2^u} \otimes k^{2^v})^*$ yields $\sum_{x, y} \xi(e_x \otimes e_y)\, (e_x)_a \otimes (e_y)_b$, which is a $2^u \times 2^v$ matrix between $a$ and $b$. Any $2^u \times 2^v$ matrix has rank at most $\min(2^u, 2^v) = 2^{\min(u, v)}$. $\blacksquare$

### Exercise 2 (The "easy" direction of star duality)
Write $S_w^{\otimes h} = \prod_{i \in J} E_{pi}(2^{hw_i})$. Viewing any tensor $T \in \bigotimes_{i \in J} k^{2^{hw_i}}$ as a covector $\xi_T$ on the center space at $p$ and contracting $\xi_T$ against $S_w^{\otimes h}$ at $p$ outputs **exactly $T$** on $J$ (with trivial leg at $p$)! By restriction monotonicity and multiplicativity of any extension $F'$:
$$F(T) = F'(\iota T) \le F'(S_w^{\otimes h}) = \prod_{i \in J} 2^{h w_i d_{F'}(p, i)} \implies \frac{\log_2 F(T)}{h} \le \sum_{i \in J} w_i d_{F'}(p, i). \qquad \blacksquare$$

### Exercise 3 (Midpoint existence)
Set $\lambda_a = \lambda_b = \frac{1}{2} d_F(a, b) \ge 0$. Clearly $\lambda_a + \lambda_b = d_F(a, b)$, so Theorem 1.3(1) directly supplies an extension $F'$ on $J \cup \{p\}$ with $d_{F'}(a, p) = d_{F'}(p, b) = \frac{1}{2} d_F(a, b)$ and $F'(\iota T) = F(T)$ for all $T$ on $J$.

---

## Chapter 1.3: Moving Indices with Exterior Algebra

### Exercise 1 (Concrete CAR check on $\bigwedge^1 k^3$)
- For $(i, j) = (1, 1)$: $L_1(e_1) = e_1 \wedge e_1 = 0$, so $D_1 L_1(e_1) = 0$. Meanwhile $D_1(e_1) = 1 \in \bigwedge^0 k^3$, so $L_1 D_1(e_1) = e_1 \wedge 1 = e_1$. Sum: $0 + e_1 = e_1 = \delta_{11} e_1$. ✓
- For $(i, j) = (2, 1)$: $L_2(e_1) = e_2 \wedge e_1$, so $D_1(e_2 \wedge e_1) = (-1)^1 e_2 = -e_2$. Meanwhile $D_1(e_1) = 1$, so $L_2 D_1(e_1) = e_2$. Sum: $-e_2 + e_2 = 0 = \delta_{21} e_1$. ✓

### Exercise 2 (Child table differences)
- Left child: $\min(N_0, N_1 + c) - N_1 = \min(N_0 - N_1, c) = \min(D, c)$. ✓
- Right child: $N_0 - \min(N_1, N_0 - c) = \max(N_0 - N_1, c) = \max(D, c)$. ✓

### Exercise 3 (Synchronized vs. independent coupling)
At $t = 1/2$ with $a = c$ and $b = e$:
- Independent coupling picks $(a, a), (b, b), (a, b), (b, a)$ each with probability $1/4$, giving expected price $\frac{1}{4}(0 + 0 + d(a,b) + d(b,a)) = \frac{1}{2} d(a, b)$.
- Synchronized coupling picks $(a, a)$ and $(b, b)$ each with probability $1/2$, giving expected price $\frac{1}{2}(0 + 0) = 0$ (which matches the exact price $0$ when both ends coincide at $[a, b]_{1/2}$!).

---

## Chapter 1.4: Crossing Wires Force Euclidean Geometry

### Exercise 1 (Killing the Hamming square)
Side lengths are $1/2$ and diagonals are $1$:
- Left-hand side: $d(A, C)^2 + d(B, D)^2 = 1^2 + 1^2 = 2$.
- Right-hand side: $d(A, B)^2 + d(B, C)^2 + d(C, D)^2 + d(D, A)^2 = 4 \cdot (1/2)^2 = 1$.
Since $2 \not\le 1$, the Hamming square violates the CAT(0) quadrilateral inequality by a factor of $2$!

### Exercise 2 (Testing $\ell_\infty$ directly)
With $x = (1, 0)$, $y = (0, 1)$, $z_+ = (1, 1)$, and $\varepsilon = 0.2$:
- $x - \varepsilon z_+ = (0.8, -0.2) \implies \|x - \varepsilon z_+\|_\infty = 0.8$.
- $y - \varepsilon z_+ = (-0.2, 0.8) \implies \|y - \varepsilon z_+\|_\infty = 0.8$.
- Total cost: $0.8 + 0.8 + 0.2\sqrt{2} \approx 1.6 + 0.2828 = 1.8828 < 2$!

### Exercise 3 (Deriving the quadrilateral inequality)
Let $m = [A, C]_{1/2}$. Apply the squared midpoint inequality on $AC$ with $z = B$ and $z = D$:
$$d(B, A)^2 + d(B, C)^2 \ge 2d(B, m)^2 + \tfrac{1}{2}d(A, C)^2,$$
$$d(D, A)^2 + d(D, C)^2 \ge 2d(D, m)^2 + \tfrac{1}{2}d(A, C)^2.$$
Add the two inequalities and use $2d(B, m)^2 + 2d(D, m)^2 \ge (d(B, m) + d(m, D))^2 \ge d(B, D)^2$:
$$d(A, B)^2 + d(B, C)^2 + d(C, D)^2 + d(D, A)^2 \ge d(B, D)^2 + d(A, C)^2. \qquad \blacksquare$$
