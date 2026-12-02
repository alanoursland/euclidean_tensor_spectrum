# Chapter 4.4: The Diagonal Contradiction

> **Status:** `Draft`  
> **Source:** `diagonal.tex` (& `trace-appendix.tex`)  
> **Prerequisites:** [Chapter 4.3](03-spectral-lens-and-amortized-simulation.md), [Appendix D.4 (Diagonalization)](../../appendices/D-core-cs-theory-refresher.md)  
> **Next:** [Chapter 5.1: Turning Spectral Prices into Lower Bounds](../05-applications/01-lower-bounds-and-applications.md)

---

## Learning Goals
By the end of this chapter, you will see the **entire proof of Theorem 1.2 and Theorem 1.1 snap shut**:
- Construct the **exact grid** $Z(a)$ of universal weighted RAM ticks and the **accelerated grid** $\widehat{Z}(a)$ using Theorem 4.6's compressed network $X$.
- See how the **Spectral Lens Lemma** guarantees $H(Z(a) - \widehat{Z}(a)) < H(I)$ for **every** controller program $a$.
- Understand **trace distribution (`lem:trace`)**: compressing the accelerated evaluator's RAM trace and distributing its factors across the exact ticks while keeping each external wire pair together.
- Trigger the self-referential **diagonal contradiction** $Z(a) = \widehat{Z}(a) + I \implies H(I) < H(I)$!

---

## 1. Setting the Stage: Exact Grid $Z(a)$ vs. Accelerated Grid $\widehat{Z}(a)$

Fix our finite prime field $F$ with hypothetical largest flat dimension $k \ge 1$. Put $V = 2^w$ ($w \to \infty$).
1. **The Universal Tick:** Fix a universal weighted Word RAM ($64w$-bit words, time cap $m \asymp V / w^{c_0}$, $P = V^{1 - o(1)}$ input pins). Compiling its trace into a trivalent bit network has size $\le V$, where the overhead exponent $c_0$ is **fixed once and for all**!
2. **The Compressed Cell $X$:** Apply **Theorem 4.6 (Amortized Simulation)** with a huge saving exponent $A$ (chosen *later*, larger than all fixed simulation overheads $c_0 + c_1 + c_2$!). Exposing the $qP$ pins (costing $2kqP = o(D_*)$ in gap) gives a trivalent network $X$ approximating $q$ universal ticks with gap $D = D_*/2 = V^{1 - o(1)}$ and exactly $B = \lceil q V / w^A \rceil$ catalyst pairs per direction (size $O_k(B)$).
3. **The $k$-Dimensional Grid:** Place $g^k$ cells on $\{3, 6, \dots, 3g\}^k$ ($T = g^k q$ tick slots total), with $K = 2 g^{k-1} B$ external wire pairs in each of the $k$ directions ($E = kK$ pairs total).
4. **The Controller $a$:** For any $w^2$-bit deterministic program $a$, define two tensors $Z(a)$ and $\widehat{Z}(a)$ on the $E$ external wire pairs as sums over $\ell$-bit selectors ($\ell = V^{1 - o(1)}$):
   - For each selector, $a$ assigns each external pair to a grid line in its direction (between $B$ and $3B$ pairs per line), may **touch** each pair at most once (delivering both of its rail bits to two pins of one tick on that line), and leaves $\ge B$ untouched catalyst passages at every cell.
   - **$Z(a)$** puts the **exact** $q$ universal ticks + through-identities at every cell.
   - **$\widehat{Z}(a)$** substitutes the **compressed** network $X$ at every cell!

By the **Spectral Lens Lemma (Lemma 4.5)** at foci $\pm R e_j$ (with $R = V^{o(1)}$ chosen so $Eg^2/R = o(D)$ and $R(\ell + g^k) = o(D)$), for **every** controller program $a$:
$$H\bigl(Z(a) - \widehat{Z}(a)\bigr) \le 2RE - D + O_k(Eg^2/R) + 2kR(\ell + g^k) < 2RE = H(I)!$$

---

## 2. The Accelerated Evaluator & Trace Distribution (`lem:trace`)

Because $X$ has size only $O_k(B) = O_k(qV / w^A)$, a single fixed weighted RAM **evaluator** can compute any entry of $\widehat{Z}(a)$ (given $a$, the description of $X$, and the $2E$ external bits) by guessing a selector, simulating $a$, and contracting the $g^k$ copies of $X$—in total path time:
$$U \asymp g^k B w^{c_1},$$
where $c_1$ is independent of $A$!

Now compare $U$ against the **exact grid's** total tick time budget $T m = (g^k q)(V / w^{c_0})$:
$$\frac{U w^{c_2}}{T m} = O\!\left(w^{c_0 + c_1 + c_2 - A}\right) = o(1) \qquad \text{as soon as we pick } A > c_0 + c_1 + c_2!$$
**The exact grid has strictly more total computational capacity than it takes to evaluate $\widehat{Z}(a)$!**

One subtle engineering hurdle remains: how do we **split** the evaluator's work among the $T = g^k q$ independent ticks so that (i) both bits of each external pair go to the *same* tick (one touch per rail!), and (ii) the controller decides rail assignments from a short $o(\ell)$-bit string *before* seeing the external bit values?

> **Lemma 4.7 (Distribution with Paired Inputs — `lem:trace`):**  
> Applying the wire compressor (`thm:compressor`) for $s = o(w)$ blocks to the evaluator's RAM trace expands its value on input-advice string $u$ as
> $$\sum_h \sum_{t \in \{0, 1\}^{L(h)}} \prod_j f_{h, j}\bigl(u|_{J_{h, j}},\, t\bigr),$$
> where each history $h$ and shared wire string $t$ fit in $o(\ell)$ bits, the sets $J_{h, j}$ partition $u$ while **keeping every external pair together**, and the factor work charges satisfy $\sum_j W_j \le U w^{c_2}$ and $\max_j W_j \le V^{0.6}$!

Grouping factors by logarithmic resource buckets and dealing them **round-robin** across the $T$ ticks balances *every* tick's time, pin count, and per-direction rail load simultaneously—keeping every tick well inside its budget $m$ and $P$, and leaving $\ge B$ untouched catalyst rails at every cell!

---

## 3. Programming $Z(a) = \widehat{Z}(a) + I$ (The Contradiction!)

![Self-referential diagonalization colliding with the Spectral Lens bound](../../figures/fig_4_4_diagonal_contradiction.png)

Now **choose $a$** to encode this exact controller! (Notice there is zero circularity: the universal tick, its approximation $X$, and the evaluator were all fixed *before* $a$ was chosen, and the controller simply reads the bytes of its own input string $a$ when feeding the ticks!)

- **Branch 1 (one designated selector):** Touch no external rails, return $1$ at every tick $\implies$ contributes the exact through-identity **$I$**.
- **Branch 2 (every other accepted selector $(h, t)$):** Route each external pair to its assigned tick and let each tick evaluate its assigned factors $f_{h, j}$ $\implies$ summing over $(h, t)$ yields **exactly $\widehat{Z}(a)$**!

Adding both branches entry-by-entry over $F$:
$$Z(a) = \widehat{Z}(a) + I \quad \Longrightarrow \quad Z(a) - \widehat{Z}(a) = I \quad \Longrightarrow \quad H\bigl(Z(a) - \widehat{Z}(a)\bigr) = H(I) = 2RE!$$
This directly **contradicts** the strict Spectral Lens bound $H(Z(a) - \widehat{Z}(a)) < 2RE$!

---

## 4. Q.E.D. — Completing Theorem 1.2 and Theorem 1.1!

Watch the entire chain of dominos fall in four lines:
1. No finite prime field $F = \mathbb{F}_p$ can have a finite largest spectral flat dimension $k$.
2. Therefore spectral flats of arbitrarily large (hence every) finite dimension exist over every $\mathbb{F}_p$.
3. By **Field Transfer** (Chapter 3.1), spectral flats of every finite dimension exist over **every field** (**Theorem 1.2**!).
4. By **Theorem 2.4 (`thm:hilbert`)** and the **Mean-Width Law (`thm:flatlaw`)** (Unit 2), **every real Hilbert space $K$ over every field $k$** carries a compatible, isometry-invariant, homogeneous, jointly convex spectral price system in which a binary wire costs $\|u - v\|$ and a shared $q$-valued label on $S$ costs $W(S)\log_2 q$ (**Theorem 1.1**!). $\blacksquare$

---

## Exercises

1. **Where did we use $A > c_0 + c_1 + c_2$?** Trace the three fixed exponents $c_0$ (universal tick size), $c_1$ (evaluator path time), and $c_2$ (trace distribution overhead), and verify why *none* of them depends on $A$—so picking $A > c_0 + c_1 + c_2$ is completely non-circular!
2. **Why two branches?** What would happen if controller $a$ *only* had Branch 2 (so $Z(a) = \widehat{Z}(a)$)? Why is Branch 1 ($+ I$) essential to trigger the contradiction?
