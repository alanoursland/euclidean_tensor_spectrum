# Chapter 3.1: Field Transfer & Cube Exclusion

> **Status:** `Draft`  
> **Source:** `ports.tex`  
> **Prerequisites:** [Chapter 1.4 (Cube Filling)](../01-spectral-geometry/04-crossing-wires-and-cat0.md), [Chapter 2.3](../02-mean-width-hilbert/03-from-flats-to-hilbert-space.md)  
> **Next:** [Chapter 3.2: Port Graphs: Nonlinear Expanders](02-port-graphs-nonlinear-expanders.md)

---

> **Notation Shift Alert (Units 3–4):**  
> From here through Chapter 4.4, we follow the paper's Part II–III notation: **$F$** denotes a **finite prime field** $\mathbb{F}_p$, and **$k \ge 1$** denotes the **largest realized dimension of a spectral flat** over $F$!

---

## Learning Goals
By the end of this chapter, you will be able to:
- Prove **Field Transfer (`lem:transfer`)**: if spectral $a$-flats exist over every finite prime field $\mathbb{F}_p$, they exist over **every** field (including $\mathbb{R}$, $\mathbb{C}$, and $\mathbb{Q}$).
- Construct a $1$-dimensional spectral line $\mathbb{R}$ over every field directly from $2$-party matrix rank.
- Deduce **Cube Exclusion**: if a finite field $F$ has a largest flat dimension $k \ge 1$, then the corners of the Euclidean unit $(k+1)$-cube $Q_{k+1} = \{0, 1\}^{k+1}$ are **uniformly bounded away** from all Hadamard spectral spaces over $F$.

---

## 1. Field Transfer: Reducing to Finite Prime Fields

We want to prove **Theorem 1.2 (Existence of Spectral Flats)**: over *every* field, there is a spectral flat of every positive finite dimension $a \ge 1$. Our first reduction eliminates all infinite and characteristic-$0$ fields at once!

> **Lemma 3.1 (Field Transfer — `lem:transfer`):**  
> Fix an integer $a \ge 1$. If spectral $a$-flats exist over every finite prime field $\mathbb{F}_p$, then they exist over every field.

### Proof
It suffices to realize the Euclidean distance array of every finite list of points in $\mathbb{R}^a$ inside some spectral space over the target field—because once we can realize every finite list in $\mathbb{Q}^a$ (containing $0$), taking a pointed metric ultralimit along an exhaustion of $\mathbb{Q}^a$ builds an isometric copy of $\mathbb{Q}^a$, and metric completion (Chapter 1.1) extends it to $\mathbb{R}^a$!

- **Characteristic $p > 0$:** Every field of characteristic $p$ contains $\mathbb{F}_p$. By **Field Transfer for Spectral Points** (Chapter 1.2, `lem:comparison`), extending scalars from $\mathbb{F}_p$ to the larger field preserves all joint spectral values on the finite list of pairwise binary wires!
- **Characteristic $0$:** Every field of characteristic $0$ contains $\mathbb{Q}$. For a fixed finite list in $\mathbb{R}^a$ of positive diameter, we have a spectral point over $\mathbb{F}_p$ realizing its wire distances for *every* prime $p$, with scale $\delta(S)$ sandwiched between the diameter and a spanning-tree length (Chapter 1.1). Now take the countably many tensors with **rational** coordinates in standard bases: for each tensor, its denominators avoid all sufficiently large primes $p$, so we can reduce it modulo $p$. By a diagonal subsequence over $p \to \infty$, all scales and rational tensor evaluations converge simultaneously! Every rational restriction, tensor product, and direct sum survives reduction mod $p$ for large $p$, so the limit defines a genuine spectral point over $\mathbb{Q}$ realizing the exact Euclidean distances—and extending scalars from $\mathbb{Q}$ covers every characteristic-$0$ field! $\blacksquare$

---

## 2. Maximal Flat Dimension $k \ge 1$ & Cube Exclusion

Suppose for the sake of **contradiction** that Theorem 1.2 fails! By Lemma 3.1, there is a **finite prime field $F = \mathbb{F}_p$** over which some Euclidean dimension $a$ cannot be realized.

First, does a $1$-dimensional spectral flat (a line $\mathbb{R}$) always exist? **Yes!**
- Start with the $2$-party matrix rank on $\{0, 1\}$, giving two points at distance $1$.
- Embed into a complete geodesic spectral space (Theorem 1.8) to get an isometric unit segment $[0, 1]$.
- Rescale the segment by $j \to \infty$ about its midpoint $1/2$ and take a pointed metric ultralimit (Chapter 1.1): you obtain an isometric copy of the entire real line $\mathbb{R}$!

Since realized dimensions are downward closed (restricting $\mathbb{R}^d$ to a coordinate subspace gives $\mathbb{R}^{d-1}$) and $1$ is realized, there is a **largest realized spectral flat dimension $k \ge 1$** over $F$. We fix $F$ and $k$ all the way until the contradiction in Chapter 4.4!

> **Key Geometric Consequence — Uniform Cube Exclusion:**  
> Let $Q_{k+1} = \{0, 1\}^{k+1}$ be the $2^{k+1}$ corners of the unit Euclidean $(k+1)$-cube. In maximum norm on $2^{k+1} \times 2^{k+1}$ matrices, the distance matrix of $Q_{k+1}$ stays at **strictly positive distance** from the set of all distance matrices realizable in Hadamard (complete CAT(0)) spectral spaces over $F$ (even allowing arbitrary positive rescaling)!

![Why maximal flat dimension k uniformly excludes the (k+1)-cube](../../figures/fig_3_1_cube_exclusion.png)

**Why?** Suppose some sequence of rescaled Hadamard spectral spaces over $F$ approached the distance matrix of $Q_{k+1}$ arbitrarily closely.
1. Passing to a pointed metric ultralimit realizes the $2^{k+1}$ corners of $Q_{k+1}$ **exactly**.
2. By the **Cube Filling Theorem** (Chapter 1.4), geodesic interpolation fills in the entire solid Euclidean $(k+1)$-cube $[0, 1]^{k+1}$ isometrically!
3. Rescaling about its center $(\frac{1}{2}, \dots, \frac{1}{2})$ by factors $j \to \infty$ and taking another pointed ultralimit produces a full **$(k+1)$-flat** $\mathbb{R}^{k+1}$—contradicting the maximality of $k$!

In the rest of Unit 3, we will exploit this single geometric obstruction ($Q_{k+1}$ exclusion) **twice**:
- **Globally (Chapter 3.2):** To build bounded-degree nonlinear expanders (**port graphs**).
- **Locally (Chapters 3.3–3.5):** To build **almost-linear catalytic permutation routers** ($\operatorname{Tag}(h, h)$).

---

## Exercises

1. **Line blow-up:** Verify explicitly that rescaling the unit interval $[0, 1]$ by $2n$ about its midpoint $1/2$ maps $[0, 1]$ to $[-n, n]$, so the pointed ultralimit as $n \to \infty$ is isometric to $\mathbb{R}$.
2. **Squared distances on $Q_\ell$:** Verify that for any two corners $x, y \in \{0, 1\}^\ell$ of the unit Euclidean $\ell$-cube, their **squared** Euclidean distance $\|x - y\|_2^2$ equals their **Hamming distance** (the number of coordinates where they differ).
