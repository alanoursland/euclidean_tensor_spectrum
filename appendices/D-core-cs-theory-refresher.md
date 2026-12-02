# Appendix D: Core CS Theory & Diagonalization Refresher

> **Status:** `Draft`  
> **Tier:** 1 (Baseline Refresher) — *Only the exact CS theory and algorithms used in Units 3–4.*

---

## D.1 Boolean Circuits, Trivalent Networks, and Unique Witnesses

A **Boolean circuit** computes a function using constant-arity gates (AND, OR, NOT, COPY). In this paper (starting in Chapter 3.3), circuits are generalized to **trivalent bit networks** over a finite field $F$:
- Every wire carries a single bit $\{0, 1\}$.
- Every vertex is a local tensor of degree at most $3$ (a table of up to $2^3 = 8$ entries in $F$).
- **Why degree $\le 3$ loses nothing:** Any bounded-arity gate, Boolean gate, or bit-copying fan-out tree can be built from degree-3 tensors at constant size overhead.
- **Unique-witness compilation:** Suppose a deterministic verification circuit checks a relation $R(x, y)$ using an auxiliary witness $w$, such that every valid input $(x, y)$ has **exactly one** accepting witness $w$ (and invalid inputs have $0$). Turning the verifier into a trivalent bit network and summing over the internal witness bits $w$ produces the exact $0/1$ indicator tensor of $R$ over **every** field $F$ (no accidental cancellations modulo $p$, because $1 \equiv 1 \pmod p$!).

---

## D.2 Sorting Networks & Stable Radix Sort

Three classic sorting primitives appear in Chapters 3.5 and 4.2:
1. **Batcher's Bitonic Sort:** An oblivious sorting network of size $O(n \log^2 n)$ comparators. Used whenever $n$ is polylogarithmic or polynomial in $h$, where an extra $\operatorname{polylog}$ factor is negligible!
2. **AKS Sorting Network (Ajtai–Komlós–Szemerédi):** An oblivious sorting network of optimal size $O(n \log n)$ comparators. Gives the exact baseline size $O(nwh)$ for $\operatorname{Tag}(h, w)$ in Chapter 3.5.
3. **Stable Radix Sort:** Sorts records with $h$-bit keys by sorting on $k_0$-bit digits from least significant to most significant in $h/k_0$ passes. "Stable" means ties preserve their prior order (easily enforced by appending the original index to the key). Used in Chapter 3.5's **packing wide records** bound!
4. **Leighton's Column Sort (Chapter 4.2):** Lifts a black-box sorter of length $b$ to sort length $L \gg b$ in $O((\log L / \log b)^C)$ passes. Used to lift $\operatorname{Tag}(h, h)$ gates to polynomial-length sorts and simultaneous dictionary lookups!

---

## D.3 Word RAMs & Deterministic Trace Verification (The TinyRAM Trick)

How do you turn a $T$-step **Word RAM** computation (which uses dynamic random-access memory reads and writes!) into a static **trivalent tensor network** of size $O(T \operatorname{polylog} T)$?

Instead of simulating a giant memory array at every step (which would cost $O(T^2)$), we use the **memory-checking / TinyRAM trick** (also famous in zk-SNARKs!):
1. **Guess the chronological execution trace:** At each time step $t = 1, \dots, T$, guess the CPU registers and the memory record `(time t, address a, op READ/WRITE, value v)`. Checking that step $t$ transitions legally to step $t+1$ is purely **local**!
2. **Verify memory consistency by sorting:** Sort all memory records by **`(address, time)`** using a sorting network (Batcher or $\operatorname{Tag}$-based sort).
3. **Local scan:** In `(address, time)` order, all accesses to the same address $a$ sit right next to each other in chronological order! A single linear scan verifies that every `READ` returns either `0` (initial memory) or the value of the immediately preceding `WRITE` to that address!

![Sorting a RAM trace by address and time](../figures/fig_appD_ram_trace_sort.png)

Because the RAM is deterministic (or we fix canonical padding for unused records), each valid computation has **exactly one** valid trace—so by the unique-witness principle, the resulting trivalent network computes the exact weighted RAM value over $F$!

---

## D.4 Universal Machines & Self-Referential Diagonalization

Finally, Chapter 4.4's grand contradiction is a modern cousin of the **Halting Problem** and **Ryan Williams's Algorithmic Method** (proving lower bounds from faster-than-trivial algorithms):

1. **Universal Interpreter:** A single fixed RAM program $U$ can simulate *any* other program $a$ (given $a$'s code as input) with only polynomial-in-$w$ overhead per step.
2. **Self-Reference (Kleene's Recursion Theorem idea):** Because the universal machine $U$ and its compressed approximation $X$ are fixed *before* we choose a controller program $a$, we are free to pass $a$'s own description as data to $U$!
3. **The Diagonal Trap:**
   - Suppose a structural hypothesis (here: "there is a largest flat dimension $k$") implies that every size-$V$ computation can be approximated in amortized size $V / (\log V)^A$ for arbitrarily large $A$.
   - Pick $A$ large enough to beat all simulation overheads. Then an **exact** grid of universal RAMs $Z(a)$ has enough time budget to simulate its own **accelerated** version $\widehat{Z}(a)$ *and* add a fixed non-zero perturbation $I$ (the identity wire tensor):
     $$Z(a) = \widehat{Z}(a) + I.$$
   - Yet the approximation guarantee (the Spectral Lens Lemma) insists $H(Z(a) - \widehat{Z}(a)) < H(I)$ for *every* $a$.
   - Plugging in our diagonal controller $a$ yields $H(I) < H(I)$—**contradiction!** Therefore the structural hypothesis must be false!
