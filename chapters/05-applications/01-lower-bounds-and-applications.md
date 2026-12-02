# Chapter 5.1: Turning Spectral Prices into Lower Bounds

> **Status:** `Draft`  
> **Source:** `intro.tex` & `README.md` (companion applications)  
> **Prerequisites:** [Chapter 2.3](../02-mean-width-hilbert/03-from-flats-to-hilbert-space.md)

---

## Learning Goals
By the end of this chapter, you will:
- Understand the general **Lower-Bound Template** enabled by Theorem 1.1.
- See how spectral prices in high-dimensional Hilbert space compare a target tensor against *any* network (or sum of alternative networks) that computes it.
- Understand at a conceptual level how this single geometric tool drives the headline companion applications: **matrix multiplication**, **fixed-petal sunflowers**, and **arithmetic circuits / Fourier transforms / tape complexity**.

---

## 1. The Lower-Bound Template

Now that Theorem 1.1 is proved over **every field $k$** and **every real Hilbert space $K$**, how do theoretical computer scientists actually *use* it to prove lower bounds?

Suppose a computational model (a tensor network, an arithmetic circuit, a bilinear algorithm, or a sum of $m$ alternative wirings) produces a target tensor $T$ on output sites $S$:
$$T = \sum_{i=1}^m N_i.$$
Each alternative $N_i$ is built by contracting a graph of wires (say edge $e$ carries dimension $q_e$) and local tensors at some internal/auxiliary sites.

**The 3-Step Lower-Bound Recipe:**
1. **Place the output sites $S$ cleverly in a high-dimensional Hilbert space $K$** so that the target tensor's price $H(T; x)$ is provably **large** (for example, using the exact wire formula for graph tensors, or the Mean-Width Law $H(\Delta_S(q)) = W(S)\log_2 q$ for shared labels!).
2. **Upper-bound each network $N_i$:** Place the auxiliary vertices of $N_i$ at optimal locations in $K$. Because local contractions never increase price and independent wires add prices,
   $$H(N_i; x) \le \sum_{\text{edge } e \in N_i} \|u_e - v_e\| \log_2 q_e.$$
   Crucially, **compatibility** lets each alternative $N_i$ use completely *different* auxiliary sites!
3. **Apply the ordinary-sum bound:**
   $$H(T; x) \le \max_{1 \le i \le m} H(N_i; x) + W(S)\log_2 m.$$

Whenever a candidate network or circuit is "too small" (too few edges, or too few alternatives $m$), the right-hand side is strictly smaller than $H(T; x)$—**proving an unconditional lower bound!**

> **Why Couldn't We Do This With Ordinary Matrix Rank?**  
> Ordinary matrix rank across a single cut $A \mid B$ is just a $1$-dimensional (or $0/1$-valued) placement—it can only test *one* bipartition of the inputs/outputs at a time! Placing sites in a high-dimensional Hilbert space $K$ lets a **single** Strassen spectral point simultaneously enforce *Euclidean geometry* across exponentially many directions and cuts—while preserving direct-sum additivity!

---

## 2. Conceptual Tour of the Companion Applications

As outlined in `intro.tex` and the source paper's `README.md`, different facets of Theorem 1.1 unlock breakthroughs across TCS and combinatorics:

### 1. Matrix Multiplication Lower Bounds
- Recall **Figure 2 of Chapter 0.1**: three independent wires around a triangle $E_{ab}(q) \otimes E_{bc}(q) \otimes E_{ca}(q)$ represent $q \times q$ **matrix multiplication** $\langle q, q, q \rangle$, with exact price $P \log_2 q$ (where $P$ is the triangle's perimeter).
- By contrast, a rank-$r$ bilinear algorithm decomposes $\langle q, q, q \rangle$ into a sum of $r$ simple tensors—a restriction of the shared-label diagonal $\Delta_{\{a,b,c\}}(r)$, whose price is only $\frac{P}{2}\log_2 r$!
- Combining the exact wire/diagonal prices, the incremental shared-label copying bound (`lem:submod`), and high-dimensional placements yields the companion paper's lower bound on the **matrix multiplication exponent**!

### 2. Fixed-Petal Sunflowers
- A **$p$-petal sunflower** is a family of $p$ sets whose pairwise intersections all equal the same core.
- Encoding set families as tensors carrying **shared labels** $\Delta_S(q)$ ties the size of a sunflower-free set family directly to the **mean width** $W(S)$ of the site placements—yielding an exponential bound on the size of sunflower-free set families!

### 3. Arithmetic Circuits, Fourier Transforms, and Tape Complexity
- Placing the inputs and outputs of a linear/bilinear transform (like the **Discrete Fourier Transform** or **integer multiplication on tapes**) in a high-dimensional Hilbert space $K$ separates cuts of any candidate arithmetic circuit simultaneously.
- Combined with the network-compression and spectral-comparison machinery developed in Units 3–4, this yields new **arithmetic circuit lower bounds** over arbitrary fields!

---

## 3. Where to Go Next

If you want to keep exploring beyond this textbook:
- **Source Paper & Lean 4 Formalization:** Explore the original LaTeX source in `openai-tensor-spectrum/build/` and the companion Lean 4 proof of the Mean-Width Law (`SpectralFlatLaw.lean`).
- **Classical Foundations:**
  - V. Strassen (1988), *The asymptotic spectrum of tensors* (the original algebraic framework).
  - M. Christandl, P. Vrana, J. Zuiddam (2018), *Universal points in the asymptotic spectrum of tensors* (quantum functionals over $\mathbb{C}$).
  - A. Wigderson & J. Zuiddam (2023), *Asymptotic spectra: theory, applications and extensions* (comprehensive survey).
  - M. Mendel & A. Naor (2014–2015), *Nonlinear spectral calculus and super-expanders* (the Hadamard-space expander machinery behind Chapter 3.2).
  - R. Williams (2011–2014), *Nonuniform ACC circuit lower bounds* (the algorithmic-method diagonalization blueprint behind Chapter 4.4).
