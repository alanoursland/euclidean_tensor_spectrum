# Chapter 0.3: Reading Guide & Visual Roadmap

> **Status:** `Draft`  
> **Prerequisites:** [Chapter 0.2](02-strassens-asymptotic-spectrum.md)  
> **Next:** [Chapter 1.1: The Calculus of Spectral Prices](../01-spectral-geometry/01-calculus-of-spectral-prices.md)

---

## Learning Goals
By the end of this short orientation chapter, you will:
- Know the exact statement of **Theorem 1.1 (Euclidean Prices)** and **Theorem 1.2 (Existence of Spectral Flats)**.
- Hold the **entire visual roadmap** of the paper in your head before diving into technical proofs.
- Know how to navigate the textbook depending on your goals (**Core Track** vs. **Deep Track**).

---

## 1. The Destination: Theorem 1.1 (Euclidean Prices)

Everything in this book builds toward (and proves!) one headline theorem:

> **Theorem 1.1 (Euclidean Prices — OpenAI, 2026):**  
> Let $k$ be **any field** and $K$ be **any real Hilbert space** (finite- or infinite-dimensional, even uncountable). There exists a compatible assignment $H(T; x)$ to every tensor $T$ over $k$ and every placement $x = (x_1, \dots, x_r)$ of its indices in $K$ such that:
> 1. **Wires & Shared Labels:** A binary wire between $u$ and $v$ costs $\|u - v\|$. More generally, for every nonempty finite $S \subset K$ and integer $q \ge 1$,
>    $$H(\Delta_S(q)) = W(S)\log_2 q,$$
>    where $W(S) = \sqrt{2\pi}\,\mathbb{E}\max_{s \in S}\langle g, s\rangle$ is the normalized **mean width** of $\operatorname{conv}(S)$.
> 2. **Spectral Points & Compatibility:** On every finite set $S \subset K$ of positive diameter, there is a single Strassen spectral point $F_S$ such that $H(T; x) = W(S)\log_2 F_S(T)$ for every tensor placed in $S$. Enlarging $S$ never changes $H(T; x)$.
> 3. **Isometry Invariance & Homogeneity:** For every nonzero $T$, $H(T; x)$ depends on $x$ *only* through the pairwise distances $\|x_i - x_j\|$, and $H(T; tx) = t H(T; x)$ for all $t \ge 0$.

---

## 2. The Two Halves of the Book

The paper splits cleanly into two complementary halves:

![Visual roadmap of the entire textbook](../../figures/fig_0_3_proof_roadmap.png)

### Half A — Part I: Algebra $\implies$ Geometry (Units 1 & 2)
*"Assuming a Euclidean space $\mathbb{R}^d$ (a **spectral flat**) embeds into the spectrum, what does algebra force?"*
- **Unit 1 (Ch. 1.1–1.4):** From the four spectral-point axioms alone, we derive wire pseudometrics, geodesic extension, exterior-algebra joint convexity, and—via a shifted crossing identity—**CAT(0) nonpositive curvature** (Hadamard spectral spaces) and **cube filling**.
- **Unit 2 (Ch. 2.1–2.3):** On any spectral flat $\mathbb{R}^D$, copying a common label is submodular, Behrend's 3-AP-free set gives the half-perimeter triangle bound, and Minkowski geometry forces the **Mean-Width Law** $\delta(S) = W(S)$. Finally, given flats of unbounded dimension $N \to \infty$, Gaussian concentration produces a single isometry-invariant system on any Hilbert space $K$.

### Half B — Parts II & III: Why Flats Must Exist (Units 3 & 4)
*"Why must spectral flats of arbitrarily large finite dimension $d$ exist over every field?"* (**Theorem 1.2**)
- **Unit 3 (Ch. 3.1–3.5):** Prove by contradiction! If some dimension fails, field transfer gives a finite prime field $F = \mathbb{F}_p$ with a **largest** flat dimension $k \ge 1$. That uniformly excludes the $(k+1)$-cube $Q_{k+1}$, which produces **two** powerful CS tools:
  1. **Port graphs** (bounded-degree nonlinear expanders for CAT(0) spectral spaces).
  2. **Cheap catalytic tagged-permutation gates** ($\operatorname{Tag}(h, h)$ of size $O(2^h h^{1+r})$ for any $r > 0$), built via adaptive probing with catalyst rulers and radix packing.
- **Unit 4 (Ch. 4.1–4.4):** Plug both tools together! A 6-party CAT(0) motif + port graphs compresses wire networks using $\operatorname{Tag}(h, h)$ gates; substituting the cheap catalytic gates + splicing catalyst wires across a $k$-grid (**the Spectral Lens**) gives an **amortized speedup** $V / (\log V)^A$ for universal weighted RAMs. Finally, an exact grid of RAMs simulates its own accelerated evaluator *plus* an identity wire $I$, forcing $H(I) < H(I)$—**contradiction!**

---

## 3. How to Read This Book

| If your goal is... | Follow this path | Key Appendices |
| :--- | :--- | :--- |
| **Understand the framework & use it for lower bounds** | **Core Track:** Units 0 $\to$ 1 $\to$ 2 $\to$ 5 | Appendices A, B, C, E.1–E.4 |
| **Master the full existence proof (CS + Math synthesis)** | **Deep Track:** Core Track + Units 3 $\to$ 4 | Appendices D, E.5, F |

> **Watch Out for One Notation Shift!**  
> In Part I (Units 0–2), $k$ denotes the **ground field** and $K$ denotes the **Hilbert space**. In Parts II–III (Units 3–4), the paper switches to writing $F$ for the **finite prime field** and $k$ for the **largest flat dimension**. We will flag this clearly at the start of Unit 3 and in [Appendix F: Glossary](../../appendices/F-glossary.md).

You are now ready to dive into **[Chapter 1.1: The Calculus of Spectral Prices](../01-spectral-geometry/01-calculus-of-spectral-prices.md)**!
