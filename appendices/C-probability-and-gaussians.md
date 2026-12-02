# Appendix C: Probability & Gaussians Refresher

> **Status:** `Draft`  
> **Tier:** 1 (Baseline Refresher) — *Only the exact probability and Gaussian facts used in this book.*

---

## C.1 Expectation, Variance, and Chebyshev's Inequality

For any real random variable $X$:
- **Linearity of expectation:** $\mathbb{E}[a X + b Y] = a\,\mathbb{E}[X] + b\,\mathbb{E}[Y]$ holds **always**, even when $X$ and $Y$ are *not* independent!
- **Coupling invariance for additive functions (Chapter 1.3):** Suppose $g(x_1, \dots, x_r) = c_0 + \sum_{i=1}^r f_i(x_i)$ is a sum of single-coordinate functions. Then for *any* two joint distributions $\mu, \nu$ with the **same marginals** on each $x_i$,
  $$\mathbb{E}_\mu[g(X)] = c_0 + \sum_{i=1}^r \mathbb{E}[f_i(X_i)] = \mathbb{E}_\nu[g(X)].$$
  This elementary fact is the linchpin of the Joint Convexity proof in Chapter 1.3!
- **Variance & Chebyshev's Inequality:** $\operatorname{Var}(X) = \mathbb{E}[(X - \mathbb{E}X)^2] = \frac{1}{2}\mathbb{E}[(X - X')^2]$ (where $X'$ is an independent copy of $X$), and for any $\varepsilon > 0$:
  $$\Pr\bigl(|X - \mathbb{E}X| \ge \varepsilon\bigr) \le \frac{\operatorname{Var}(X)}{\varepsilon^2}.$$

---

## C.2 Standard Gaussian Vectors $G \sim N(0, I_D)$

A **standard Gaussian vector** $G = (G_1, \dots, G_D) \sim N(0, I_D)$ in $\mathbb{R}^D$ has independent standard normal coordinates $G_i \sim N(0, 1)$ with density $(2\pi)^{-1/2} e^{-t^2/2}$.

Four properties make $G$ the cleanest way to define **mean width** (Chapter 2.2) and prove **Hilbert-space invariance** (Chapter 2.3):

1. **Rotational invariance:** For any orthogonal matrix $Q \in O(D)$, $QG$ has the exact same distribution as $G$.
2. **1D projections:** For any vector $v \in \mathbb{R}^D$, the inner product $\langle G, v \rangle$ is a 1D normal random variable $N(0, \|v\|^2)$—i.e., it has the same distribution as $\|v\| G_1$.
3. **The normalization constant $\sqrt{2\pi}$:** Let $a_+ = \max(a, 0)$. Direct integration gives:
   $$\mathbb{E}[(G_1)_+] = \frac{1}{\sqrt{2\pi}} \int_0^\infty t e^{-t^2/2}\,dt = \frac{1}{\sqrt{2\pi}} \implies \sqrt{2\pi}\,\mathbb{E}[(G_1)_+] = 1, \quad \sqrt{2\pi}\,\mathbb{E}|G_1| = 2.$$
   Therefore, for a line segment $S = [0, v]$ of length $\|v\|$:
   $$W(S) = \sqrt{2\pi}\,\mathbb{E}\max\{0, \langle G, v \rangle\} = \sqrt{2\pi}\,\|v\|\,\mathbb{E}[(G_1)_+] = \|v\|!$$
4. **Translation & dimension independence:**
   - Translating $S$ by a vector $a$ adds $\langle G, a \rangle$ (which has mean $0$) to $\max_{x\in S}\langle G, x\rangle$, leaving $W(S)$ unchanged!
   - Embedding $S \subset \mathbb{R}^D$ isometrically into $\mathbb{R}^{D'}$ ($D' > D$) adds extra orthogonal coordinates of $G$ that never enter $\langle G, x \rangle$, so $W(S)$ is **independent of the ambient dimension**!

![Gaussian mean width of a triangle](../figures/fig_appC_gaussian_projection.png)

---

## C.3 The Gaussian Poincaré Inequality (4-Line Proof!)

In Chapter 2.3, we need to show that any $L$-Lipschitz function $f(G)$ of a standard Gaussian vector $G \in \mathbb{R}^M$ concentrates tightly around its mean, with variance **independent of the dimension $M$**!

> **Lemma (Gaussian Poincaré Inequality):** If $f: \mathbb{R}^M \to \mathbb{R}$ is $L$-Lipschitz (i.e., $|f(x) - f(y)| \le L\|x - y\|_2$), then
> $$\operatorname{Var}\bigl(f(G)\bigr) \le \frac{\pi^2}{8} L^2.$$

**Proof (for smooth $f$; general Lipschitz follows by smoothing):**
Let $G'$ be an independent copy of $G$, and interpolate along the circle:
$$Z_s = G \cos s + G' \sin s, \qquad \dot{Z}_s = -G \sin s + G' \cos s \qquad (0 \le s \le \tfrac{\pi}{2}).$$
Notice that for every $s$, $Z_s$ and $\dot{Z}_s$ are **independent** standard Gaussian vectors! By the Fundamental Theorem of Calculus and Cauchy–Schwarz:
$$2\operatorname{Var}(f(G)) = \mathbb{E}\bigl[(f(G') - f(G))^2\bigr] = \mathbb{E}\!\left[\left(\int_0^{\pi/2} \langle \nabla f(Z_s), \dot{Z}_s \rangle\,ds\right)^2\right] \le \frac{\pi}{2} \int_0^{\pi/2} \mathbb{E}\bigl[\langle \nabla f(Z_s), \dot{Z}_s \rangle^2\bigr]\,ds.$$
Conditioning on $Z_s$, since $\dot{Z}_s \sim N(0, I_M)$ is independent of $Z_s$, we have $\mathbb{E}[\langle \nabla f(Z_s), \dot{Z}_s \rangle^2 \mid Z_s] = \|\nabla f(Z_s)\|_2^2 \le L^2$. Integrating from $0$ to $\pi/2$ gives $2\operatorname{Var}(f(G)) \le \frac{\pi^2}{4} L^2$. $\blacksquare$

*(In Chapter 2.3, $L = O(N^{-1/2})$ for an $N \times m$ Gaussian projection $A = G/\sqrt{N}$, so $\operatorname{Var} = O(N^{-1}) \to 0$!)*
