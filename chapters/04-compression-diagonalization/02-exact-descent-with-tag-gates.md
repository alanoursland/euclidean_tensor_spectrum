# Chapter 4.2: Exact Descent with Tagged-Permutation Gates

> **Status:** `Draft`  
> **Source:** `exact.tex`  
> **Prerequisites:** [Chapter 4.1](01-motifs-and-network-compression.md), [Chapter 3.5](../03-cube-exclusion-routing/05-almost-linear-tagged-permutations.md)  
> **Next:** [Chapter 4.3: The Spectral Lens & Amortized Simulation](03-spectral-lens-and-amortized-simulation.md)

---

## Learning Goals
By the end of this chapter, you will understand:
- **Proposition 4.3 (`prop:oracle-descent`):** Given a field $F$ with ports, $d = 2^{O((\log h)^2)}$ copies of *any* normalized trivalent network $G$ (size $m$, $e$ open bits) can be computed **exactly** in size $O(d(m/h^a + e\operatorname{polylog} h))$ using only trivalent gates + $\operatorname{Tag}(h, h)$ calls!
- **Leighton's Column Sort (`lem:sort-lift`):** How to lift length-$2^h$ tagged-permutation gates to sort lists of polynomial length $l \le N^J$ and perform simultaneous dictionary lookups.
- **Stacking into lanes & replicas:** How batching $d = BLR$ copies resolves the tension between *short keys* (for vertex lookup tables) and *long streams* (for wire-equality sorting).

---

## 1. Length Lifting via Column Sort (`lem:sort-lift`)

Theorem `thm:compressor` (Chapter 4.1) gives an exact expansion where every term has few wire bits—but those bits live at dynamically chosen positions, and we must wire the entire sum into **one concrete network**! To route compressed wires and look up vertex contractions, we need stable sorts on lists of length $l$ up to $N^J$ (where $N = 2^h$), using **only** calls to $\operatorname{Tag}(h, h)$!

> **Lemma 4.4 (Lifting the Length of a Sort — `lem:sort-lift`, Leighton 1985):**  
> A sort of length $l \ge b$ ($b = 2^h$) can be carried out using $O(u^C)$ layers and at most $O((l/b) u^C)$ independent sorts of length $b$, where $u = 1 + \frac{\log l}{\log b}$.

**How one lifting step works ($L = k b'$ with $k^2 \le b'/2$):**
1. Arrange the $L$ items into $k$ columns of height $b'$, and **sort each column**.
2. Deal each column's sorted items cyclically into $k$ new columns (each new column gets $b'/k$ items from each old column), and **sort the new columns**.
3. List in row-major order: for *any* threshold cut in the total order, the counts of items below the cut in any two columns differ by at most $k$, so the unsorted "boundary window" has width at most $k^2 \le b'/2$!
4. Sort aligned blocks of $b'$ consecutive items, then half-shifted blocks (shifted by $b'/2$)—resolving every boundary window in 4 total passes!

Iterating $b_{i+1} = 2^{\lfloor \frac{5}{4}\log b_i \rfloor}$ lifts $\operatorname{Tag}(h, h)$ to any polynomial length $N \le l \le N^J$ at cost $O((l + N)h)$. And two stable sorts + one linear scan implement **simultaneous dictionary lookup** (sort queries & dictionary entries together by key, scan each group to answer queries, sort back to original order)!

---

## 2. Exact Descent with Tagged-Permutation Gates (`prop:oracle-descent`)

> **Proposition 4.3 (Descent with Tagged-Permutation Gates — `prop:oracle-descent`):**  
> Let $F$ have ports (Chapter 3.2). There is a constant $a \in (0, 1)$ such that for any normalized trivalent network $G$ of size $\le m \in [N, N^J]$ with $e$ open bits ($N = 2^h$), there is a batch size $d = 2^{O((\log h)^2)}$ and an **exact** network for $G^{\otimes d}$ of size
> $$O\!\left(d\left(\frac{m}{h^a} + e \operatorname{polylog} h\right)\right)$$
> using only trivalent gates and calls to $\operatorname{Tag}(h, h)$ (charging every incident wire!).

### The Proof Architecture (Stacking $d = B L R$ Copies!)
A compressed bit plays two conflicting roles:
- **Arc matching** wants long ($\Theta(h)$-bit) strings so each $h$-bit tag amortizes over $h$ payload bits.
- **Vertex evaluation** wants short ($O(h^{0.6})$-bit) records so a single hardwired lookup table of size $\le \sqrt{N} = 2^{h/2}$ can evaluate every vertex contraction over $F$!

**How stacking $d = B L R$ copies solves both at once:**
Take $s = \lceil 2a \log h \rceil$ compressor blocks (shrinking internal wire width by $2^{-s} \approx h^{-2a}$!) and stack:
- $L = 2^{b_0 s}$ **lanes** consumed by the $s$ blocks,
- $B = \lceil h^{1/2} \rceil$ copies of $G$ per lane, and
- $R = 2^{\lceil 4\log h \rceil}$ identical **replicas** sharing the exact same layout pattern (so every final position, called a **host**, has $R$ copies)!

Now the circuit computes $G^{\otimes d}$ in three clean stages:
1. **Build Program Keys:** From the guessed motif-term selectors, local Boolean circuits compute each host-replica's **program key** ($2^{O(s)}\operatorname{polylog} h = O(h^{0.1})$ bits, describing its local contraction tree) and verify the global layout-energy sums.
2. **Match All Wires in $h$-Bit Streams:** At each host, concatenate its incident operand bits across all $R$ replicas into a long **stream** (padded to $h$-bit rows), bin-pack host allocations into $h^8$-row bins, and run **one sort-and-scan** (via lifted $\operatorname{Tag}(h, h)$!) to verify that every internal arc's two endpoint streams match and every exterior stream matches the $e$ open inputs! Total allocated bit count: $S_* = O(d(m/h^{2a} + e))$.
3. **Evaluate All Vertex Factors via Lookup Table:** Inside each bin, a tiny local bit RAM (verified by Batcher sorting, costing only $\operatorname{polylog} h$ overhead!) rearranges the stream bits back into per-replica `(program key, operand)` records of length $O(h^{0.6}) \le \lfloor h/2 \rfloor$ bits, packed into $\lfloor h/2 \rfloor$-bit rows. Because each row has $\le h/2$ bits, there are at most **$2^{h/2} = \sqrt{N}$** possible rows! Hardwire their scalar products over $F$ into a single table of size $\sqrt{N}$ and answer all rows at once via **simultaneous lookup**!

Total size: $O(S_* \operatorname{polylog} h) = O(d(m/h^a + e\operatorname{polylog} h))$! $\blacksquare$

---

## Exercises

1. **Check the lookup table size:** Why can we hardwire a lookup table of size $\sqrt{N} = 2^{h/2}$ inside a circuit of size $O(d m / h^a)$ for $m \ge N = 2^h$? *(Notice $\sqrt{N} = o(N/h^a) \le o(m/h^a)$!)*
2. **Column-sort boundary window:** In Lemma 4.4, if $k = 4$ and $b' = 32$ ($L = 128$), verify $k^2 = 16 \le b'/2 = 16$, and trace why an aligned pass + a half-shifted pass (shifted by $16$) resolves every possible boundary window of width $\le 16$.
