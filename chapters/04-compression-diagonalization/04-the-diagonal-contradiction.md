# Chapter 4.4: The Diagonal Contradiction

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `diagonal.tex` (& `trace-appendix.tex`)  
> **Prerequisites:** [Chapter 4.3](03-spectral-lens-and-amortized-simulation.md), [Appendix D](../../appendices/D-core-cs-theory-refresher.md)  
> **Next:** [Chapter 5.1: Turning Spectral Prices into Lower Bounds](../05-applications/01-lower-bounds-and-applications.md)

---

## Learning Goals
- Follow the grand finale of the paper: turning the amortized speedup $V/(\log V)^A$ into an **impossible self-referential contradiction** $H(I) < H(I)$!
- Understand how the **exact grid** $Z(a)$ and **accelerated grid** $\widehat{Z}(a)$ are wired by a controller $a$.
- See how **trace distribution** (`lem:trace`) splits the accelerated evaluator across the exact grid's ticks while keeping each external wire pair together.
- Watch the proof of **Theorem 1.2 (Existence of Spectral Flats)** and **Theorem 1.1 (Main Theorem)** snap shut!

---

## 1. The Exact Grid $Z(a)$ vs. Accelerated Grid $\widehat{Z}(a)$
- *[PSEUDO-TEXT]* Each of the $g^k$ grid cells holds $q$ copies of a **universal weighted RAM** ("tick", size $\le V$, time cap $m \asymp V/w^{c_0}$, $P$ pins).
- Theorem `thm:collapse` gives a compressed network $X$ for $q$ ticks using $B = \lceil qV/w^A \rceil$ catalyst pairs per direction.
- For any $w^2$-bit controller program $a$ (choosing rail-to-line assignments and at most one touch per rail):
  - $Z(a)$ = exact grid tensor; $\widehat{Z}(a)$ = grid with each cell replaced by $X$.
  - By the **Spectral Lens Lemma**: $H(Z(a) - \widehat{Z}(a)) < 2RE = H(I)$ for *every* $a$!

## 2. Distributing the Accelerated Evaluator's Trace (`lem:trace`)
- *[PSEUDO-TEXT]* A single weighted evaluator computes any entry of $\widehat{Z}(a)$ in time $U \asymp g^k B w^{c_1}$.
- Because we can choose $A > c_0 + c_1 + c_2$, the evaluator's total work $U w^{c_2}$ is **strictly smaller** than the exact grid's total capacity $Tm = g^k q m$!
- Apply the wire compressor *one more time* (`lem:trace`) to split the evaluator's RAM trace into factors $f_{h,j}$ with short shared wire string $t$ ($o(\ell)$ bits), keeping each external pair together; distribute factors round-robin across the $T$ exact ticks so every tick stays well within its time and pin budgets!

## 3. Programming $Z(a) = \widehat{Z}(a) + I$ (The Contradiction!)
- *[PSEUDO-TEXT]* Choose $a$ to encode this exact controller (reading its own code $a$ as data!):
  - **Branch 1 (one selector):** Touch no rails, return $1$ at every tick $\implies$ contributes the through identity $I$.
  - **Branch 2 (all other selectors $(h,t)$):** Route each external pair to its assigned tick and run the distributed evaluator $\implies$ sums to $\widehat{Z}(a)$!
- Entry-by-entry over $F$: $Z(a) = \widehat{Z}(a) + I \implies H(Z(a) - \widehat{Z}(a)) = H(I) = 2RE$, contradicting $H(Z(a) - \widehat{Z}(a)) < 2RE$!
- **Q.E.D.:** No finite prime field has a largest flat dimension $k$ $\implies$ spectral flats exist in all finite dimensions over every field (Theorem 1.2) $\implies$ Euclidean spectral prices exist on every real Hilbert space $K$ over every field (Theorem 1.1)!
- **[PLANNED FIGURE `fig_4_4_diagonal_contradiction.png`]:** Schematic of the self-referential loop: Exact Grid $Z(a)$ runs Distributed Evaluator for $\widehat{Z}(a)$ + Identity Branch $I$, colliding with the Spectral Lens bound $H(Z(a) - \widehat{Z}(a)) < H(I)$.
