# Chapter 3.5: Almost-Linear Tagged Permutations

> **Status:** `Skeleton / Pseudo-text`  
> **Source:** `width.tex` (& `compaction.tex`)  
> **Prerequisites:** [Chapter 3.4](04-adaptive-probing-and-routing.md), [Appendix D](../../appendices/D-core-cs-theory-refresher.md)  
> **Next:** [Chapter 4.1: Motifs and Wire-Network Compression](../04-compression-diagonalization/01-motifs-and-network-compression.md)

---

## Learning Goals
- Understand **Theorem `thm:cheaptag`**: under a maximal flat dimension $k$, $\operatorname{Tag}(h, h)$ admits a catalytic trivalent approximation of size $O(2^h h^{1+r})$ for *every* $r > 0$ (arbitrarily close to linear in port count!) and huge gap $\ge 2^h 2^{-C(\log 2h)^2}$.
- Master the three algorithmic engines inside the proof:
  1. **Gap amplification by sparse exact corrections** (truncating $(X+E)^{\otimes s}$, compaction graphs, AKS exact gates, Batcher RAM trace checking).
  2. **Pruning the routing identity** (discarding low-catalyst terms $\implies$ tight surviving traffic $\implies$ recursive shorter calls).
  3. **Width-profile induction + stable radix packing** (comparing wide payloads $w = h^a$ against narrow payloads $w = h$ to force overhead exponent $r_* = 0$).

---

## 1. Exact Baseline & Gap Amplification (`lem:tag-amplification`)
- *[PSEUDO-TEXT]* Exact $\operatorname{Tag}(h, w)$ costs $O(nwh)$ via an AKS sorting network.
- **Amplification trick:** Expand $(X + E)^{\otimes s}$ and keep only terms with $\le p = \lfloor s/h \rfloor$ error positions $E$.
  - Discarded terms have $> s/h$ errors $\implies$ gap multiplies by $\sim s/(2h)$!
  - Retained terms only need exact $f$ modules at $\le p$ active slots! Use a bounded-degree compaction graph (`lem:slack-compaction`) to route active slots to $O(p)$ exact AKS modules, and verify the deterministic routing RAM trace with a Batcher network (Appendix D)!

## 2. Pruning the Routing Identity & Recursive Shorter Calls (`lem:tag-shorter`)
- *[PSEUDO-TEXT]* Tensor the routing identity with $\delta_\pi$ and sum over permutations $\pi \in S_n$ to get $\operatorname{Tag}(h, w) \otimes I$.
- **Pruning:** Drop every term whose cross-layer catalyst spend is $< 2MN_c/w - n$. Each dropped term has price $\le 2N_c - nw/M$, and summing over $2^{O(nh\operatorname{polylog} h)}$ selectors adds only $o(nw)$ (since $w \ge h^{1+\kappa}$!) $\implies$ exposed gap $\Omega(nw)$!
- Surviving terms obey $\sum_{t>0} (\lambda y + t^p) \le 11n$, so all positive-scale traffic packs into recursive calls of shorter address length $h' = Th + o(h)$ and narrower width $w' = \lceil Y w \rceil$!

## 3. The Width Profile $r(a)$ & Stable Radix Packing (`prop:tag-width-packing`)
- *[PSEUDO-TEXT]* Define $r(a)$ = overhead exponent at payload width $w = \lceil h^a \rceil$ (size $O(n w h^{r(a)})$), with $r_* = r(1)$ and $r_\infty = \inf_{a\ge 1} r(a)$.
- **Direction 1 (Packing wide records):** Stable radix sort with digit length $k_0 = \lfloor h^{1/a} \rfloor$ and pack size $P \approx h^{B-1}$ proves
  $$r_* \le 1 - \frac{1}{a} + \max\{r(a)/a, r_\infty\}.$$
- **Direction 2 (Strong induction on $h$):** Shorter calls prove $r(a) \le u(a)$ for any smooth barrier function $u$ with $u(1) > r_*$ and $0 \le -u' < 1$.
- **Closing the trap:** If $r_* > 0$, pick a decreasing barrier $u$ steep enough near $a=1$ and low enough at $r_*/3$ that Direction 1 yields $r_* < r_*$ — contradiction! Thus $r_* = 0$!
- **[PLANNED FIGURE `fig_3_5_width_profile_trap.png`]:** Plot of the barrier curve $u(a)$ vs. $a \ge 1$ showing how steep initial slope + low plateau forces $r_* = 0$.
