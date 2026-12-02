# Exercise Solutions — Unit 3: When There Are Too Few Euclidean Directions

---

## Chapter 3.1: Field Transfer & Cube Exclusion

### Exercise 1 (Line blow-up)
Let $X_n$ be the interval $[0, 1]$ with rescaled metric $d_n(u, v) = 2n |u - v|$ and basepoint $o_n = 1/2$. The map $\phi_n(u) = 2n(u - 1/2)$ is an isometry from $(X_n, d_n, o_n)$ onto $([-n, n], |\cdot|, 0)$. Every real number $x \in \mathbb{R}$ lies in $[-n, n]$ for all $n \ge |x|$, so the pointed ultralimit is isometric to $(\mathbb{R}, |\cdot|, 0)$. $\blacksquare$

### Exercise 2 (Squared distances on $Q_\ell$)
For $x, y \in \{0, 1\}^\ell$, each coordinate satisfies $(x_i - y_i)^2 = |x_i - y_i| = \mathbf{1}_{x_i \ne y_i}$. Summing over $i = 1, \dots, \ell$ gives $\|x - y\|_2^2 = \sum_{i=1}^\ell \mathbf{1}_{x_i \ne y_i} = d_{\rm Ham}(x, y)$. $\blacksquare$

---

## Chapter 3.2: Port Graphs: Nonlinear Expanders

### Exercise 1 (Connectivity check)
With $x_v = 0$ on component $A$ and $x_v = 1$ on component $B$ (no edges between $A$ and $B$):
- Every edge $(i, j)$ has both endpoints in the same component, so $d(x_i, x_j) = 0 \implies \mathcal{E}_G(x) = 0$.
- Meanwhile $\mathcal{V}(x) = \frac{2 |A|\,|B|}{|V|^2} > 0$.
No finite $\gamma$ can satisfy $\mathcal{V}(x) \le \gamma \cdot 0$, so every port graph must be connected! $\blacksquare$

### Exercise 2 (Grassmannian distances for $m = 2$)
- $U + V = \operatorname{span}(e_1, e_2, e_3)$ has dimension $3 = 2 + 1$ (adjacent, $r = 1$).
- $U + V' = \operatorname{span}(e_1, e_2, e_3, e_4) = \mathbb{F}_2^4$ has dimension $4 = 2 + 2$ (complementary, $r = 2$). ✓

---

## Chapter 3.3: Borrowed Wires & Tagged Permutations

### Exercise 1 (Port count of $\operatorname{Tag}(h, w)$)
- First list $(p_a)_{a=0}^{2^h-1}$: $2^h \cdot w$ bits.
- Second list $((a_i, q_i))_{i=0}^{2^h-1}$: $2^h \cdot (h + w)$ bits.
- Total: $2^h(2w + h)$ open bit ports. At $w = h$: $3 \cdot 2^h h$. ✓

### Exercise 2 (Pin-exposing cost)
Write $X - f \otimes I_X = \sum_{z \in \{0,1\}^p} \delta_z \otimes (X|_z - f|_z \otimes I_X)$, where $\delta_z$ is the local indicator of pin assignment $z$ at the origin $0$. Each of the $2^p$ terms has price $\le h_X - D$ (since $\delta_z$ is local at $0$ and adds price $0$). The star from $0$ to $\{\pm e_1, \dots, \pm e_k\}$ has total edge length $2k$, bounding the summation scale $\delta$ by $2k$. Applying the ordinary-sum bound gives:
$$H(X - f \otimes I_X) \le (h_X - D) + 2k \log_2(2^p) = h_X - (D - 2kp). \qquad \blacksquare$$

---

## Chapter 3.4: Adaptive Probing & Multidirectional Routing

### Exercise 1 (Catalyst ruler expansion)
Since $\|\alpha\| = 1$:
$$\|M\alpha + u\| - M = \sqrt{M^2 + 2M\langle u, \alpha \rangle + \|u\|^2} - M = M\sqrt{1 + \frac{2\langle u, \alpha \rangle}{M} + \frac{\|u\|^2}{M^2}} - M = \langle u, \alpha \rangle + O(M^{-1}). \qquad \blacksquare$$

### Exercise 2 (Surviving budget check)
Split the sum in Theorem 3.7(4) into cross-layer links ($t = 0$) and positive-scale links ($t > 0$):
$$\sum_{t > 0} (\lambda y + t^p) \le \sum_{\text{all links}} (\lambda y + t^p) - \sum_{\text{cross-layer}} \lambda y \le \left(10n + \frac{2MN_c}{w}\right) - \left(\frac{2MN_c}{w} - n\right) = 11n. \qquad \blacksquare$$

---

## Chapter 3.5: Almost-Linear Tagged Permutations

### Exercise 1 (Check the trap algebra)
With $r_* = 0.6$, $b_0 = 0.72$, $e_0 = 0.04$, $t = 0.45$, we have $a = 1 + t = 1.45$ and $u(1.45) = 0.6 + 0.04 - 0.72(0.45) = 0.316$:
- Linear-drop term: $1 - \frac{1}{1.45} + \frac{0.316}{1.45} = \frac{0.45 + 0.316}{1.45} = \frac{0.766}{1.45} \approx 0.528 < 0.6$! ✓
- Plateau term: $1 - \frac{1}{1.45} + \frac{0.6}{3} = 0.3103 + 0.20 = 0.5103 < 0.6$! ✓
Both are strictly below $r_* = 0.6$, triggering the contradiction $r_* < r_*$!

### Exercise 2 (Why pruning needs $w \ge h^{1+\kappa}$)
Each discarded term saves $nw / M$ below the through-price $2N_c$. Summing over $2^{O(nh\operatorname{polylog} h)}$ discarded terms adds $O_k(nh\operatorname{polylog} h)$ via the ordinary-sum bound. For the net gap $\frac{nw}{M} - O_k(nh\operatorname{polylog} h)$ to stay positive ($\Omega(nw)$), we need $nh\operatorname{polylog} h = o(nw)$, i.e. $w \gg h\operatorname{polylog} h$—which holds whenever $w \ge h^{1+\kappa}$ ($\kappa > 0$), but fails at $w = h$!
