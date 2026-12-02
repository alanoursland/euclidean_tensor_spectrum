# Chapter 0.3: Reading Guide & Visual Roadmap

> **Status:** `Skeleton / Pseudo-text`  
> **Prerequisites:** [Chapter 0.2](02-strassens-asymptotic-spectrum.md)  
> **Next:** [Chapter 1.1: The Calculus of Spectral Prices](../01-spectral-geometry/01-calculus-of-spectral-prices.md)

---

## Learning Goals
- Hold the entire architecture of the paper in your head before diving into details.
- Understand the clean separation between **Part I (Algebra $\implies$ Geometry)** and **Parts II–III (CS Contradiction $\implies$ Existence of Flats)**.
- Know which appendices and toolboxes to consult when.

---

## 1. Statement of the Main Theorem (Theorem 1.1)
- *[PSEUDO-TEXT]* State Theorem 1.1 (Euclidean prices on any real Hilbert space $K$ over any field $k$) in plain English alongside the exact mathematical statement:
  1. $H(E_{uv}(2)) = \|u - v\|$, and $H(\Delta_S(q)) = W(S)\log_2 q$.
  2. Compatible spectral point $F_S$ on every finite $S \subset K$ with $H(T;x) = W(S)\log_2 F_S(T)$.
  3. Isometry-invariant (depends only on pairwise distances $\|x_i - x_j\|$) and positively homogeneous ($H(T; tx) = t H(T; x)$).

## 2. The Two Halves of the Proof
- *[PSEUDO-TEXT]* Explain the two big questions:
  - **Half A (Units 1–2 / Part I):** *Assuming* a Euclidean flat $\mathbb{R}^d$ lives in the spectrum, what does algebra force? Answer: CAT(0) curvature $\implies$ Mean-Width Law $\implies$ Hilbert space invariance.
  - **Half B (Units 3–4 / Parts II–III):** *Why* must spectral flats of arbitrarily large dimension $d$ exist over every field? Answer: Suppose there is a largest flat dimension $k$ over a finite field $\mathbb{F}_p$. That excludes the $(k+1)$-cube, which gives both **nonlinear expanders** and **cheap catalytic routers** $\implies$ impossible RAM speedup $\implies$ diagonal contradiction!
- **[PLANNED FIGURE `fig_0_3_proof_roadmap.png`]:** High-level visual dependency diagram of the entire book (expanding Paper Figure 2 to include Part I feeding into Parts II–III and back to Theorem 1.1).

## 3. How to Navigate This Book
- *[PSEUDO-TEXT]* Quick table showing which Appendices (A–E) pair with which Units, and how to read on the **Core Track** vs. **Deep Track**.
