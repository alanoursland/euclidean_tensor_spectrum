# Where Does This Fit in University Math & CS Curricula?

This paper (*Euclidean geometry in the asymptotic spectrum of tensors*) is a **genuine hybrid** of pure mathematics and theoretical computer science (TCS). It sits right on the fault line where **algebraic complexity theory** meets **metric/convex geometry** and **functional analysis**.

---

## 1. Where It Fits in a University Curriculum

### Short Answer
- **Level:** Advanced graduate / PhD topics course (or a capstone reading course for a very strong double-major in Math + CS).
- **Department:** It would most naturally be **cross-listed** between **Mathematics** and **Computer Science (Theory)** — e.g., `CS 3xx / MATH 3xx: Asymptotic Tensor Spectra & Geometric Complexity`.
  - **Part I** (Strassen's spectrum, CAT(0) geometry, mean width, Hilbert space concentration) feels like **70% Pure Math / 30% TCS**.
  - **Parts II & III** (nonlinear expanders, sorting networks, RAM trace verification, catalytic compression, diagonalization) feel like **80% TCS (Complexity Theory & Algorithms) / 20% Pure Math**.

### Closest Real-World University Courses
1. **Algebraic Complexity Theory** (CS Theory / Math) — Strassen's matrix multiplication, asymptotic rank, border rank, arithmetic circuits, geometric complexity theory (GCT).
2. **Metric Geometry & Embeddings in TCS** (CS Theory / Math) — Bourgain's theorem, expanders, Mendel–Naor nonlinear spectral gaps, CAT(0) / Hadamard spaces, Banach space geometry.
3. **Computational Complexity Theory** (CS Theory) — Circuit lower bounds, Ryan Williams's algorithmic method (faster algorithms $\implies$ lower bounds), diagonalization, catalytic computing.

---

## 2. Math Requirements for a CS Degree (and What's Missing!)

A standard undergraduate **CS degree** usually requires:
- Calculus I–II (sometimes III)
- Linear Algebra (1 semester, mostly matrices & eigenvalues)
- Discrete Math (sets, graphs, combinatorics, basic proofs)
- Probability & Statistics (1 semester)
- Algorithms & Theory of Computation (big-$O$, sorting, Turing machines, undecidability/diagonalization)

**Would the extra math be in the Math Department?**
**Yes — almost all of the missing prerequisites live in the Math Department** (though some TCS departments teach specialized "Math for TCS" courses covering probability, convex optimization, and spectral graph theory).

Here is the exact gap map between a standard CS undergrad and this paper:

| Paper Component | Standard CS Undergrad? | Where You Normally Learn It | What You Actually Need (Minimum Viable Version) |
| :--- | :--- | :--- | :--- |
| **Tensors, tensor products, contractions, bilinear maps** | Partially (Linear Algebra) | Math Dept (Abstract Linear Algebra / Multilinear Algebra) | Concrete multi-index arrays + tensor network diagrams (much easier than abstract category theory!) |
| **Semirings, fields ($\mathbb{F}_p$, algebraic closure), localization** | No (maybe $\mathbb{F}_p$ in Crypto) | Math Dept (Abstract Algebra I & II) | Basic ring/field axioms + why characteristic $p$ vs. $0$ matters + polynomial roots |
| **Exterior algebra ($\bigwedge^k V$), creation/annihilation ($D_j L_i + L_i D_j = \delta_{ij} I$)** | No | Math Dept (Multilinear Algebra / Differential Geometry) or Physics (Fermions) | Just the concrete subset basis of $\bigwedge^b k^Q$ and the 2-line anticommutation check! |
| **Compactness, Tychonoff, Hahn–Banach, Krein–Milman, Ultralimits** | No | Math Dept (Real Analysis + Functional Analysis + Point-Set Topology) | Intuition for "limits of finite spaces" and separating a point from a convex cone |
| **Metric geometry, geodesics, CAT(0) / Hadamard spaces** | No | Math Dept (Metric Geometry / Riemannian Geometry) | Just 3 inequalities: triangle, Busemann convexity, and the squared midpoint (parallelogram) inequality! |
| **Convex geometry, support functions, Minkowski sums, mean width** | No | Math Dept (Convex Geometry / High-Dim Probability) | Concrete geometry in $\mathbb{R}^2$ and $\mathbb{R}^3$ (half-perimeter of polygons, Gaussian projections) |
| **Zariski closure / algebraic geometry** | No | Math Dept (Algebraic Geometry) | Only one 5-line lemma: polynomial maps on $U \mapsto U^{\otimes n}$ have polynomially bounded span! |
| **Gaussian concentration & Poincaré inequality** | Sometimes (ML / Prob) | Math or Stats/CS (High-Dim Probability) | Variance of Lipschitz functions of Gaussians + Chebyshev's inequality |
| **Convex optimization, Fenchel conjugate, Bregman divergence** | Sometimes (ML / Opt) | CS/OR/Math (Convex Optimization) | Strongly convex potentials and gradient bounds |
| **Expanders, replacement product, sorting networks (AKS, Batcher, Leighton)** | Partially (Algorithms) | CS Dept (Grad Algorithms / Pseudorandomness) | Graph spectral gap intuition + oblivious sorting + RAM trace verification |
| **Universal machines, self-reference, diagonalization** | Yes! (Theory of Comp) | CS Dept (Computability & Complexity) | Kleene's recursion theorem / Ryan Williams's algorithmic-method template |

---

## 3. Crucial Pedagogical Insight for Our Textbook

Because this paper pulls from **6+ distinct math/CS subfields**, almost *nobody* (not even most math or CS PhDs!) walks in knowing all of them.

The secret to teaching this cleanly in a self-contained Markdown textbook is:
1. **Modular "Just-in-Time" Math Toolboxes:** Never require a full semester of Functional Analysis or Algebraic Geometry up front. Introduce only the exact 1-page lemma needed, with concrete finite-dimensional examples.
2. **Diagram-First Intuition:** Represent tensors as **wire networks / string diagrams** (just like the paper's own TikZ figures, which we can render with Mermaid / ASCII / SVG). Every algebraic rule (restriction, contraction, direct sum, crossing) becomes visually obvious.
3. **Two-Track Depth:**
   - **Core Track (Conceptual + Part I in full):** Anyone with Linear Algebra + Basic Probability + Algorithms can learn *what* the framework is, *why* spectral prices give Euclidean geometry and mean width, and *how* to use it for lower bounds (like matrix multiplication and sunflowers).
   - **Deep Track (Parts II & III — The Existence Proof):** Step-by-step guided tour of the contradiction proof, isolating each big machine (Port Graphs, Adaptive Probing, Catalytic Routing, Network Compression, Spectral Lens, Diagonalization) as a clean black-box contract before opening the hood!
