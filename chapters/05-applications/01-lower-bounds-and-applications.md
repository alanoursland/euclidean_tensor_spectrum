# Chapter 5.1: Turning Spectral Prices into Lower Bounds

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `intro.tex` & `README.md` (companion paper pointers)  
> **Prerequisites:** [Chapter 2.3](../02-mean-width-hilbert/03-from-flats-to-hilbert-space.md)

---

## Learning Goals
- Understand *how* Theorem 1.1 is actually used as a **lower-bound engine** in theoretical computer science and combinatorics.
- See the general template: **Target Tensor Price $\le$ Network Price** (by monotonicity + additivity + ordinary-sum bound).
- Get a conceptual overview of the headline applications mentioned in the paper:
  1. **Matrix multiplication exponent** (triangle of independent wires + shared-leg copying).
  2. **Fixed-petal sunflowers** (shared labels $\Delta_S(q)$ and mean width).
  3. **Arithmetic circuits, Fourier transforms, and tape complexity** (high-dimensional Hilbert placements separating computation cuts).

---

## 1. The Lower-Bound Template
- *[PSEUDO-TEXT]* If a tensor network (or sum of $m$ alternative networks) computes a target tensor $T$ on sites $S \subset K$:
  1. Choose a clever placement $x: S \hookrightarrow K$ (possibly in high-dimensional Euclidean/Hilbert space!) that makes $H(T; x)$ **large**.
  2. Bound the price of any candidate network computing $T$ by placing its internal vertices optimally and summing edge-wire lengths (plus $W(S)\log_2 m$ for alternatives).
  3. Whenever $\text{Price}(T) > \text{Price}(\text{small network})$, you get a rigorous **lower bound**!

## 2. Conceptual Tour of the Companion Applications
- *[PSEUDO-TEXT]* Brief, intuitive vignettes (without reproducing full companion papers) of:
  - **Matrix Multiplication:** Three independent wires around a triangle (Figure 1, right!) vs. low-rank / circuit decompositions.
  - **Sunflowers:** Set families encoded via shared labels $\Delta_S(q)$ where mean width bounds the number of petals/sets.
  - **Arithmetic Circuits & High-Dimensional Cuts:** Using high-dimensional placements in Hilbert space to simultaneously separate many cuts of an arithmetic circuit (something a single 1D/2D cut-rank can never do!).

## 3. Where to Go Next
- *[PSEUDO-TEXT]* Pointers to the Lean 4 formalization (`SpectralFlatLaw.lean`), Strassen's original papers, Christandl–Vrana–Zuiddam quantum functionals, and Mendel–Naor nonlinear spectral calculus.
