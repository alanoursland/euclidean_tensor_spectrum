# Notes on Part III: Descent and Contradiction

Source files: `compressor.tex`, `exact.tex`, `descent.tex`, `diagonal.tex`.

---

## High-Level Picture of Part III

Part III combines the two consequences of assuming a largest flat dimension $k$ (port graphs + cheap tagged-permutation gates) to build an **impossible speedup** for universal weighted RAM computations, and then triggers a **self-referential diagonal contradiction** (in the spirit of Ryan Williams's algorithmic method for circuit lower bounds).

---

## Section-by-Section Technical Breakdown

### 1. Fixed Wire Identities & Network Compression (`compressor.tex`)
- **Theorem (Conversion of a fixed motif):** Any quadratic metric inequality over all spectral points on a finite party set,
  $$\sum_{e \in D} p_e d_e^2 \le H \sum_{e \in S} q_e d_e^2,$$
  automatically compiles (via weighted Cauchy–Schwarz + Strassen's strict spectral comparison!) into an exact ordinary-sum tensor identity replacing demand wires $W_D(b)$ by supply wires $W_S(c_\alpha)$ with quadratic width energy $\|c_\alpha\|_q^2 \le H' \|b\|_p^2 + O(1)$ for any $H' > H$.
- **Six-party energy saving (Lemma, `lem:motif`):** A clever 6-party graph ($A,B,C,D,M,N$) with two layouts ($G_1, G_2$) satisfies a CAT(0) metric inequality with factor $31/16 < 2$. Choosing the cheaper of the two layouts discards at least half the supply energy, giving a strict contraction factor $H'/2 < 1$!
- **Compression of a wire network (`thm:compressor`):** Iterating this 6-party shrinking step for $T$ blocks — and using **port graphs** (from Part II) to "refresh" and restore bounded vertex degree whenever vertices pack together — expands any bounded-degree wire network into a sum of terms whose total surviving internal wire width shrinks exponentially: $2^{-T}$ times the initial energy!

### 2. Exact Descent with Tagged-Permutation Gates (`exact.tex`)
- **Problem:** Each term in the compressed expansion has few wire bits, *but* to realize the whole sum as a single concrete circuit/network, we need to route compressed streams to their matching endpoints and evaluate local vertex contractions.
- **Solution (`prop:oracle-descent`):** Batch $d = 2^{O((\log h)^2)}$ copies of a normalized trivalent network $G$ (size $m$, $e$ open bits) together.
  - Use **Leighton's column-sorting** (`lem:sort-lift`) to lift $\operatorname{Tag}(h,h)$ gates to longer stable sorts and simultaneous table lookups.
  - Pack local contraction descriptions ("program keys" + operands) into fixed bins, verify internal wire stream matching via sort-and-scan, and evaluate local factors via a hardwired lookup table of size $\le \sqrt{N}$.
  - Result: an **exact** network for $G^{\otimes d}$ of size
    $$O\bigl(d(m/h^a + e\operatorname{polylog} h)\bigr)$$
    using only trivalent gates + $\operatorname{Tag}(h,h)$ calls! (Interior size shrinks by $h^a$!)

### 3. Amortized Simulation & The Spectral Lens (`descent.tex`)
- Now plug Part II's cheap catalytic $\operatorname{Tag}(h,h)$ approximations (size $O(2^h h^{1+r})$ with $r = a/4$) into `prop:oracle-descent`!
  - One step shrinks size per copy by $h^{a - r} \gg h^{a/2}$, **but** introduces lots of new open catalyst bits!
  - If you iterate naively, those open catalyst bits blow up the boundary cost $e$ at the next step.
- **The Spectral Lens Lemma (`lem:lens`) & Grid Reuse (`lem:reuse`):**
  - Place $g^k$ copies on a $k$-dimensional grid $\{3,6,\ldots,3g\}^k$, and place $2k$ **foci** far away at $\pm R e_j$ ($R \gg g$).
  - Splice catalyst wires along coordinate lines ("rails") running from $-R e_j$ through $g$ consecutive cells to $+R e_j$.
  - Only the two ends of each rail stay open, cutting open catalyst bits per copy by a factor of $g$!
  - Geometry pays off: the sloping end-links from the foci have length $\sqrt{a^2 + \|u\|^2} \le a + \frac{\|u\|^2}{2a}$, so the total excess length $O_k(E g^2/R)$ is tiny compared to the error gap $D$ when $R$ is large!
- **Theorem (Amortized Simulation, `thm:collapse`):** Iterating compression + catalytic substitution + grid reuse a fixed number of times $L = \lceil A/b \rceil$ gives: for *any* fixed $A$, any universal "tick" of size $V = 2^w$ with $\le V/w^{A'}$ pins has a batch of $q = V^{o(1)}$ copies approximated by a trivalent network of size $\le qV / w^A$ and pointwise gap $V^{1-o(1)}$.

### 4. The Diagonal Contradiction (`diagonal.tex`)
- Place a $k$-dimensional grid of $g^k$ cells, each containing $q$ copies of a **universal weighted RAM** ("tick", time cap $m \asymp V/w^{c_0}$, size $\le V$).
- Let $a$ be a short deterministic controller program that assigns $E$ external wire pairs to grid lines and touches each pair at most once.
  - $Z(a)$ = exact tensor computed by the grid of ticks.
  - $\widehat{Z}(a)$ = tensor obtained by replacing each cell's $q$ ticks + through-identity by the compressed network $X$ from `thm:collapse`.
  - By the **Spectral Lens Lemma**, for *every* controller $a$:
    $$H\bigl(Z(a) - \widehat{Z}(a)\bigr) < 2RE = H(I).$$
- **Self-reference + Trace Distribution:**
  - Because $X$ has size $O(qV/w^A)$ with $A > c_0 + c_1 + c_2$, a single weighted evaluator can compute any entry of $\widehat{Z}(a)$ in time $U \asymp g^k B w^{c_1}$ — **strictly smaller** than the total exact tick capacity $Tm$!
  - Using the compressor *again* (`lem:trace`), distribute the evaluator's RAM trace across the $T = g^k q$ exact ticks (keeping each external pair together so one touch delivers both bits).
  - Choose $a$ to be the controller with two branches:
    1. One selector outputs the identity $I$ (touching no wires).
    2. All other selectors run the distributed evaluator for $\widehat{Z}(a)$ (passing $a$'s own code as data!).
  - Result: $Z(a) = \widehat{Z}(a) + I \implies Z(a) - \widehat{Z}(a) = I \implies H(Z(a) - \widehat{Z}(a)) = H(I)$, contradicting the strict spectral lens inequality!
- **Conclusion:** No finite prime field can have a finite largest flat dimension $k$. By field transfer, spectral flats of every finite dimension exist over every field, completing the proof of Theorem 1.1!
