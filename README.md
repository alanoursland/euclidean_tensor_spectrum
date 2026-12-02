# Euclidean Geometry in the Asymptotic Spectrum of Tensors: A Textbook Guide

A self-contained, textbook-style Markdown tutorial for learning the mathematical framework introduced in OpenAI's paper *Euclidean geometry in the asymptotic spectrum of tensors* (November 24, 2026).

---

## What Is This Book About?

Suppose you place the indices of a tensor at points in Euclidean space (or a real Hilbert space). A **binary wire** $e_0 \otimes e_0 + e_1 \otimes e_1$ between two sites $u$ and $v$ transmits one bit between them.

> **Central Question:** Can we assign a "price" $H(T; x)$ to *every* tensor $T$ placed at sites $x$ so that:
> 1. A binary wire between $u$ and $v$ costs exactly its Euclidean distance $\|u - v\|$,
> 2. Prices respect **Strassen's asymptotic spectrum** rules (additive on tensor products, subadditive on direct sums, non-increasing under local linear maps), and
> 3. The assignment is compatible across all finite sets of sites simultaneously?

The answer is **yes**—over *every* field—and the algebra forces a remarkable geometric law: **a single bit shared among any finite set of sites $S$ must cost the normalized mean width $W(S)$ of their convex hull** (for a triangle or planar convex polygon, half its perimeter).

Even more remarkably, proving that Euclidean spaces ("spectral flats") exist inside the asymptotic spectrum in every dimension requires a bridge between **pure mathematics** (Strassen's spectrum, exterior algebra, CAT(0) nonpositive curvature, convex geometry, Hilbert-space concentration) and **theoretical computer science** (nonlinear expanders, catalytic computing, sorting networks, RAM trace verification, wire-network compression, and self-referential diagonalization).

---

## Who This Book Is For & Prerequisites

This book is written for readers with a solid **undergraduate CS or Math** foundation who want to learn the theory from the ground up—without needing six separate graduate courses beforehand.

- **Baseline Prerequisites (Tier 1):** Linear algebra, discrete math & asymptotics, basic probability & Gaussians, and core CS theory (circuits, sorting, RAMs, diagonalization). **Appendices A–D** provide short, paper-tailored refreshers for all four.
- **Advanced Math & TCS (Tiers 2–3):** Exterior algebra, compactness/Hahn–Banach, CAT(0) metric geometry, convex geometry, nonlinear expanders, and Bregman divergence are introduced **just-in-time** in the chapters and summarized in **Appendix E**.

---

## Learning Tracks

- **Core Track (Units 0–2 + Unit 5):** Master the framework itself—what spectral prices are, why algebra forces CAT(0) curvature and the mean-width law, how Hilbert-space invariance works, and how spectral prices yield complexity lower bounds.
- **Deep Track (Units 3–4):** Follow the full proof by contradiction that spectral flats exist in arbitrarily high dimensions, combining nonlinear expanders, catalytic permutation routing, wire-network compression, the Spectral Lens, and diagonalization.

---

## Table of Contents

*(Status key: `Skeleton` = hierarchical outline & pseudo-text planned; `Draft` = full prose + figures written.)*

### Unit 0: Foundations & Orientation
- **0.1** [Tensors as Wires and Networks](chapters/00-foundations/01-tensors-as-wires-and-networks.md) `Draft` *(wires, shared labels, contractions, local restrictions)*
- **0.2** [Strassen's Asymptotic Spectrum](chapters/00-foundations/02-strassens-asymptotic-spectrum.md) `Draft` *(spectral points, direct vs. ordinary sums, the 4-corner square counterexample, power-and-log)*
- **0.3** [Reading Guide & Visual Roadmap](chapters/00-foundations/03-reading-guide-and-roadmap.md) `Draft` *(how Parts I, II, and III connect)*

### Unit 1: Part I — From Algebra to Nonpositive Curvature
- **1.1** [The Calculus of Spectral Prices](chapters/01-spectral-geometry/01-calculus-of-spectral-prices.md) `Draft` *(wire pseudometrics, triangle inequality, spanning-tree & transport bounds, subset normalization, Zariski closure)*
- **1.2** [Strassen's Comparison & Geodesic Extension](chapters/01-spectral-geometry/02-strassen-comparison-and-geodesics.md) `Draft` *(strict spectral comparison, inserting midpoints, star duality)*
- **1.3** [Moving Indices with Exterior Algebra](chapters/01-spectral-geometry/03-moving-indices-exterior-algebra.md) `Draft` *(the identity $D_j L_i + L_i D_j = \delta_{ij} I$, single-index log-convexity, joint convexity, Busemann convexity)*
- **1.4** [Crossing Wires Force Euclidean Geometry](chapters/01-spectral-geometry/04-crossing-wires-and-cat0.md) `Draft` *(shifted crossing identity, norm rigidity / parallelogram law, CAT(0) Hadamard spectral spaces, filling rectangles & cubes)*

### Unit 2: Part I (cont.) — Mean Width & Hilbert Space
- **2.1** [Copying a Common Label & Submodularity](chapters/02-mean-width-hilbert/01-copying-labels-and-submodularity.md) `Draft` *(quadratic degeneration, submodularity of $\delta$, Behrend's 3-AP-free set $\to$ half-perimeter bound)*
- **2.2** [The Mean-Width Law](chapters/02-mean-width-hilbert/02-the-mean-width-law.md) `Draft` *(support functions, Gaussian mean width $W(K)$, Minkowski sums, segments & triangles, density on the sphere)*
- **2.3** [From Finite Flats to Hilbert Space](chapters/02-mean-width-hilbert/03-from-flats-to-hilbert-space.md) `Draft` *(Gaussian random projections, Poincaré variance concentration, polar decomposition, isometry-invariant prices, sharpness of $\sqrt{t^2+u^2}$)*

### Unit 3: Part II — When There Are Too Few Euclidean Directions
- **3.1** [Field Transfer & Cube Exclusion](chapters/03-cube-exclusion-routing/01-field-transfer-and-cube-exclusion.md) `Draft` *(reducing to $\mathbb{F}_p$, maximal flat dimension $k$, uniform exclusion of the $(k+1)$-cube)*
- **3.2** [Port Graphs: Nonlinear Expanders](chapters/03-cube-exclusion-routing/02-port-graphs-nonlinear-expanders.md) `Draft` *(Grassmannian gap from cube exclusion, Mendel–Naor Poincaré inequalities, balanced replacement products)*
- **3.3** [Borrowed Wires (Catalysts) & Tagged Permutations](chapters/03-cube-exclusion-routing/03-catalysts-and-tagged-permutations.md) `Draft` *(trivalent bit networks, $\operatorname{Tag}(h,w)$, catalytic gap $D$, Substitution Lemma)*
- **3.4** [Adaptive Probing & Multidirectional Routing](chapters/03-cube-exclusion-routing/04-adaptive-probing-and-routing.md) `Draft` *(catalyst axes as coordinate rulers, Fenchel duality & Bregman divergence, routing protocols)*
- **3.5** [Almost-Linear Tagged Permutations](chapters/03-cube-exclusion-routing/05-almost-linear-tagged-permutations.md) `Draft` *(gap amplification via AKS/Batcher/RAM trace checking, pruning, radix-packing induction $\to r_* = 0$)*

### Unit 4: Part III — Compression, the Spectral Lens, and Diagonalization
- **4.1** [Motifs and Wire-Network Compression](chapters/04-compression-diagonalization/01-motifs-and-network-compression.md) `Draft` *(compiling CAT(0) inequalities into wire identities, the 6-party $31/16 < 2$ motif, port-graph degree refresh)*
- **4.2** [Exact Descent with Tagged-Permutation Gates](chapters/04-compression-diagonalization/02-exact-descent-with-tag-gates.md) `Draft` *(batching copies, Leighton's column sort, shrinking interior size by $h^a$)*
- **4.3** [The Spectral Lens & Amortized Simulation](chapters/04-compression-diagonalization/03-spectral-lens-and-amortized-simulation.md) `Draft` *(splicing catalyst rails on a $k$-grid to far-away foci, the Lens Estimate, amortized size $V/(\log V)^A$)*
- **4.4** [The Diagonal Contradiction](chapters/04-compression-diagonalization/04-the-diagonal-contradiction.md) `Draft` *(universal weighted RAM ticks, distributing the accelerated trace, self-reference $Z(a) = \widehat{Z}(a) + I \implies H(I) < H(I)$)*

### Unit 5: Applications & Big Picture
- **5.1** [Turning Spectral Prices into Lower Bounds](chapters/05-applications/01-lower-bounds-and-applications.md) `Draft` *(comparing tensors against networks; conceptual tour of matrix multiplication, sunflowers, and arithmetic circuits)*

### Appendices
- **Appendix A:** [Linear Algebra & Multi-Index Arrays](appendices/A-linear-algebra-refresher.md) `Draft` *(Tier 1 refresher)*
- **Appendix B:** [Discrete Math & Asymptotics](appendices/B-discrete-math-asymptotics.md) `Draft` *(Tier 1 refresher)*
- **Appendix C:** [Probability & Gaussians](appendices/C-probability-and-gaussians.md) `Draft` *(Tier 1 refresher)*
- **Appendix D:** [Core CS Theory & Diagonalization](appendices/D-core-cs-theory-refresher.md) `Draft` *(Tier 1 refresher)*
- **Appendix E:** [Just-in-Time Pure Math Toolboxes](appendices/E-math-toolboxes.md) `Draft` *(Tier 2: exterior algebra, compactness/Hahn–Banach, CAT(0) spaces, convex geometry, Bregman divergence)*
- **Appendix F:** [Notation & Glossary](appendices/F-glossary.md) `Draft`

### Worked Exercise Solutions
- [Unit 0 Solutions](exercises/00-foundations-solutions.md) *(Chapters 0.1–0.2)*
- [Unit 1 Solutions](exercises/01-spectral-geometry-solutions.md) *(Chapters 1.1–1.4)*
- [Unit 2 Solutions](exercises/02-mean-width-hilbert-solutions.md) *(Chapters 2.1–2.3)*
- [Unit 3 Solutions](exercises/03-cube-exclusion-routing-solutions.md) *(Chapters 3.1–3.5)*
- [Unit 4 Solutions](exercises/04-compression-diagonalization-solutions.md) *(Chapters 4.1–4.4)*

---

## Reproducing the Figures

All 24 diagrams in `figures/` are generated with `matplotlib` + `numpy`. To regenerate them all in one command:

```sh
python scripts/generate_all_figures.py
```

---

## Repository Structure

```text
euclidean_tensor_spectrum/
├── README.md          # Book overview & Table of Contents (this file)
├── notes/             # Reading notes, curriculum mapping, and planning docs
├── chapters/          # Textbook chapters organized by unit
├── appendices/        # Tier 1 & Tier 2 refreshers and notation glossary
├── figures/           # Generated diagrams and visualizations
├── scripts/           # Python (matplotlib) scripts to reproduce all figures
└── exercises/         # Practice problems, hints, and worked solutions
```

---

## Source Paper

This tutorial is based on:

> OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, OpenAI Math Release preprint, November 24, 2026.
