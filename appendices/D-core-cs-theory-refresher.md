# Appendix D: Core CS Theory & Diagonalization Refresher

> **Status:** `Skeleton / Pseudo-text`  
> **Tier:** 1 (True Baseline Refresher)

---

## Scope (Only What This Book Uses)
1. **Boolean Circuits & Trivalent Networks:** Fan-in/fan-out, why any fixed-arity gate reduces to degree $\le 3$ at constant overhead, and weighted circuits over a finite field $F$.
2. **Sorting Networks & Stable Radix Sort:**
   - Oblivious sorting: Batcher's bitonic sort ($O(n\log^2 n)$) and AKS ($O(n\log n)$).
   - Stable radix sort and packing narrow records into wide words.
3. **Word RAMs & Deterministic Trace Verification (TinyRAM Trick):** How to verify a $T$-step RAM execution with a circuit by sorting time-stamped memory records by `(address, time)` and scanning to check each read matches the last write!
4. **Universal Machines & Diagonalization:**
   - Classical Halting Problem & Kleene's Recursion Theorem (a program can receive its own source code as data).
   - **Ryan Williams's Algorithmic Method:** How a *faster-than-trivial simulation algorithm* implies a *lower bound / contradiction* via diagonalization—the exact blueprint for Chapter 4.4!
- **[PLANNED FIGURE `fig_appD_ram_trace_sort.png`]:** Sorting RAM memory accesses by `(address, time)` to verify reads against writes.
