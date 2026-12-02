# Chapter 4.2: Exact Descent with Tagged-Permutation Gates

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `exact.tex`  
> **Prerequisites:** [Chapter 4.1](01-motifs-and-network-compression.md), [Chapter 3.5](../03-cube-exclusion-routing/05-almost-linear-tagged-permutations.md)  
> **Next:** [Chapter 4.3: The Spectral Lens & Amortized Simulation](03-spectral-lens-and-amortized-simulation.md)

---

## Learning Goals
- Understand **Proposition `prop:oracle-descent`**: given a field with ports, $d = 2^{O((\log h)^2)}$ copies of any normalized trivalent network $G$ (size $m$, $e$ open bits) have an **exact** network of size $O(d(m/h^a + e\operatorname{polylog} h))$ using only trivalent gates + $\operatorname{Tag}(h, h)$ calls!
- Learn **Leighton's column-sorting** (`lem:sort-lift`) to lift length-$2^h$ sorts to polynomial length $l \le N^J$ with constant overhead.
- See how stacking copies into lanes & replicas amortizes both wire-stream matching and table-lookup vertex evaluation.

---

## 1. Length Lifting via Column Sort (`lem:sort-lift`)
- *[PSEUDO-TEXT]* How to sort $L = k b'$ items using only length-$b'$ sorts in 4 passes (sort columns $\to$ deal cyclically $\to$ sort columns $\to$ aligned & half-shifted row-major blocks), then iterate $b_{i+1} = 2^{\lfloor \frac{5}{4}\log b_i \rfloor}$ to lift $\operatorname{Tag}(h,h)$ to any $l \le N^J$!
- Simultaneous dictionary lookup via two stable sorts + one scan.

## 2. Turning Compressed Expansions into Concrete Circuits (`prop:oracle-descent`)
- *[PSEUDO-TEXT]* **The tension:** Vertex table lookup wants *short* keys; arc-matching wants *long* ($\Theta(h)$-bit) streams.
- **Solution — Stack $d = B L R$ copies:**
  - $L = 2^{b_0 s}$ lanes consumed by $s = \lceil 2a \log h \rceil$ compressor blocks (shrinking internal wire width by $h^{2a}$!).
  - $B = \lceil h^{1/2} \rceil$ copies per lane; $R = 2^{\lceil 4\log h \rceil}$ identical replicas sharing the same host topology!
- **Two phases:**
  1. *Match the wires:* Concatenate replica operands into $h$-bit stream rows, bin-pack host allocations, and verify all internal/external wire equalities with a single sort-and-scan!
  2. *Evaluate vertex factors:* Pack short `(program key, operand)` records ($O(h^{0.6})$ bits) into $\lfloor h/2 \rfloor$-bit rows and answer all vertex evaluations at once via simultaneous lookup into a hardwired table of size $\le \sqrt{N}$!
- Total size: $O(d(m/h^a + e\operatorname{polylog} h))$.
