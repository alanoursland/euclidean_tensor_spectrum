# Chapter 3.1: Field Transfer & Cube Exclusion

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `ports.tex`  
> **Prerequisites:** [Chapter 1.4](../01-spectral-geometry/04-crossing-wires-and-cat0.md), [Chapter 2.3](../02-mean-width-hilbert/03-from-flats-to-hilbert-space.md)  
> **Next:** [Chapter 3.2: Port Graphs: Nonlinear Expanders](02-port-graphs-nonlinear-expanders.md)

---

## Learning Goals
- Understand how **Field Transfer** reduces proving Theorem 1.2 (existence of $a$-flats over *all* fields) to **finite prime fields** $\mathbb{F}_p$.
- See why at least a $1$-dimensional spectral line *always* exists (from 2-party matrix rank + geodesic extension + blow-up ultralimit).
- Prove **Cube Exclusion**: if a finite field $F$ has a largest realized flat dimension $k \ge 1$, then the distance matrix of the Euclidean unit $(k+1)$-cube $Q_{k+1} = \{0,1\}^{k+1}$ is uniformly bounded away from all Hadamard spectral spaces over $F$.

---

## 1. Field Transfer (`lem:transfer`)
- *[PSEUDO-TEXT]* Characteristic $p$: extend scalars from $\mathbb{F}_p$ using Lemma 1.3 (`lem:comparison`).
- Characteristic $0$: reduce rational tensors mod $p$ for primes avoiding their denominators, take a convergent subsequence of evaluations and scales $\implies$ spectral point over $\mathbb{Q}$, then extend to any char-0 field!
- Exhaust $\mathbb{Q}^a$ by finite subsets, take a pointed ultralimit, and complete to $\mathbb{R}^a$.

## 2. Existence of a Maximal Flat Dimension $k \ge 1$ & Cube Exclusion
- *[PSEUDO-TEXT]* Build a 1-flat (spectral line $\mathbb{R}$) from 2-party matrix rank + geodesic extension + rescaling to infinity.
- Assuming Theorem 1.2 fails $\implies$ fix a finite prime field $F$ with largest flat dimension $k \ge 1$.
- **Why $Q_{k+1}$ is uniformly excluded:** If some sequence of Hadamard spectral spaces over $F$ approached the distance matrix of the corners of $Q_{k+1}$, an ultralimit would realize $Q_{k+1}$ exactly; the **Cube Filling Theorem** (Chapter 1.4) would fill in the entire solid $(k+1)$-cube, and rescaling about its center $\to \infty$ would produce a $(k+1)$-flat—contradicting maximality of $k$!
- **[PLANNED FIGURE `fig_3_1_cube_exclusion.png`]:** Illustration of $Q_{k+1}$ corners $\to$ filled cube $\to$ rescaled flat $\mathbb{R}^{k+1}$.
