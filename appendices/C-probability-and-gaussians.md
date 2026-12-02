# Appendix C: Probability & Gaussians Refresher

> **Status:** `Skeleton / Pseudo-text`  
> **Tier:** 1 (True Baseline Refresher)

---

## Scope (Only What This Book Uses)
1. **Expectation, Linearity, and Coupling:** Why $\mathbb{E}_\mu [c_0 + \sum_i f_i(X_i)]$ depends *only* on the marginals of $\mu$, not the joint coupling! (Directly used in Chapter 1.3's Joint Convexity proof!)
2. **Variance & Chebyshev's Inequality:** $\Pr(|X - \mathbb{E}X| \ge \varepsilon) \le \operatorname{Var}(X)/\varepsilon^2$.
3. **Standard Gaussian Vectors $G \sim N(0, I_D)$:**
   - Rotational invariance: $QG \stackrel{d}{=} G$ for every orthogonal matrix $Q$.
   - Projection onto a unit vector $u$: $\langle G, u \rangle \sim N(0, 1)$.
   - The magic normalization constant: $\sqrt{2\pi}\,\mathbb{E}(G_1)_+ = 1$ and $\sqrt{2\pi}\,\mathbb{E}|G_1| = 2$ (gives segment length = mean width!).
   - Dimension independence: embedding $S \subset \mathbb{R}^D \hookrightarrow \mathbb{R}^{D'}$ does not change $\mathbb{E}\max_{x\in S}\langle G, x\rangle$.
4. **Gaussian Poincaré Inequality (Lipschitz Concentration):** The 4-line interpolation proof ($Z_s = G\cos s + G'\sin s$) showing $\operatorname{Var} f(G) \le \frac{\pi^2}{8} L^2$ for $L$-Lipschitz $f$ (used directly in Chapter 2.3!).
- **[PLANNED FIGURE `fig_appC_gaussian_projection.png`]:** Standard 2D Gaussian cloud projecting a triangle onto random directions $u$.
