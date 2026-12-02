# Chapter 3.5: Almost-Linear Tagged Permutations

> **Status:** `Draft`  
> **Source:** `width.tex` (& `compaction.tex`)  
> **Prerequisites:** [Chapter 3.4](04-adaptive-probing-and-routing.md), [Appendix D.2–D.3](../../appendices/D-core-cs-theory-refresher.md)  
> **Next:** [Chapter 4.1: Motifs and Wire-Network Compression](../04-compression-diagonalization/01-motifs-and-network-compression.md)

---

## Learning Goals
By the end of this chapter, you will understand **Theorem 3.9 (`thm:cheaptag`)**—the capstone of Part II—and its three interlocking algorithmic engines:
1. **Gap Amplification (`lem:tag-amplification`):** Truncating $(X + E)^{\otimes s}$ to $\le s/h$ errors and routing errors via compaction graphs to exact AKS sorters + Batcher RAM trace checks.
2. **Pruning & Shorter Calls (`lem:tag-shorter`):** Turning Theorem 3.7's routing identity into a recursive decomposition using shorter addresses $h' = Th + o(h)$ and narrower widths $w' = \lceil Y w \rceil$.
3. **The Width-Profile Induction Trap (`prop:tag-width-packing`):** Combining recursive wide-payload bounds with **stable radix packing** to drive the overhead exponent $r_* = r(1)$ all the way down to **$0$**!

---

## 1. The Headline Result of Part II (`thm:cheaptag`)

> **Theorem 3.9 (Almost-Linear Tagged Permutations — `thm:cheaptag`):**  
> Under the maximal flat dimension $k$ hypothesis (via Theorem 3.7), for **every** $r > 0$ there is a constant $C$ such that for all sufficiently large $h$, $\operatorname{Tag}(h, h)$ admits a trivalent catalytic approximation (with all data and tags exposed) of:
> - **Size:** $O\bigl(2^h h^{1 + r}\bigr)$ (including all catalyst ports!), and
> - **Gap:** at least $2^h \, 2^{-C(\log(2h))^2}$ (in particular $\ge 2^h 2^{-C'\sqrt{h}}$).

Compare this with the bare port count $3 \cdot 2^h h$ and the exact AKS baseline $O(2^h h^2)$: we have shaved off nearly an **entire factor of $h$** (down to $h^r$ for arbitrarily small $r > 0$)!

---

## 2. Engine 1: Gap Amplification by Sparse Exact Corrections

Suppose we already have an approximation $X$ to $f = \operatorname{Tag}(h, w)$ with size $S$ and gap $D$, and we need a batch of $s$ copies $f^{\otimes s}$ with a **much larger gap** $\ge sD / (2h)$, at only a constant factor $C_{\rm amp} s S$ in size!

**Lemma 3.10 (Amplification — `lem:tag-amplification`):**
Write $F_0 = f \otimes I$ and $E = F_0 - X$, so $F_0^{\otimes s} = (X + E)^{\otimes s}$.
1. **Truncate by error count:** Keep only the terms in $(X + E)^{\otimes s}$ with at most $p = \lfloor s/h \rfloor$ copies of $E$!
   - *Why is the discarded tail tiny?* Every omitted term has $> s/h$ factors of $E$. Weighting by $(hz)^{-j}$ (where $z = 2^{-D/c} \le 1/h$) and applying the binomial theorem bounds the omitted tail's relative spectral value by $(hz)^{p+1}(1 + z + 1/h)^s$, giving a price discount of at least $\frac{s}{h}(D - c(\log h + 3)) \ge \frac{sD}{2h}$!
2. **Implement the retained sum in size $O(sS)$:**
   - Each of the $s$ positions chooses one of three modes: ordinary $X$, selected correction $+F_0$, or selected correction $-X$ (with at most $p$ positions selected).
   - How do we compute the $\le p$ exact $F_0$ corrections without installing $s$ expensive exact AKS sorters?
   - **Compaction (`lem:slack-compaction`):** Repeatedly halve the list length using bounded-degree compaction graphs until $\le 4p$ slots remain, routing the $\le p$ active data words injectively into $O(p)$ exact AKS modules! Since one exact AKS module costs $O(nwh)$ and $p = \lfloor s/h \rfloor$, the total exact-module cost is $O(p \cdot nwh) = O(snw) \le O(sS)$!
   - **RAM trace check:** Verify the deterministic compaction assignment in $O(s\operatorname{polylog} s) = O(snw)$ gates using Batcher sorting on time-stamped memory records ([Appendix D.3](../../appendices/D-core-cs-theory-refresher.md#d3-word-rams--deterministic-trace-verification-the-tinyram-trick))! $\blacksquare$

---

## 3. Engine 2: Pruning the Routing Identity (`lem:tag-shorter`)

Now take a **wide** payload $w \in [h^{1+\kappa}, h^A]$. Sum the routing identity of Theorem 3.7 over all valid tag permutations $\pi \in S_n$ tensored with $\delta_\pi$:
$$\sum_{\pi \in S_n} \delta_\pi \otimes M_\pi \otimes I = \operatorname{Tag}(h, w) \otimes I.$$

1. **Prune cheap-catalyst terms:** Keep only terms whose cross-layer catalyst spend is at least $2MN_c/w - n$.
   - Every discarded term has price at most $2N_c - nw/M$.
   - There are at most $2^{O(nh\operatorname{polylog} h)}$ total terms across all permutations and selectors, so summing all discarded terms adds only $O_k(nh\operatorname{polylog} h) = o(nw)$ (this is *why* we needed $w \ge h^{1+\kappa}$!).
   - Thus the pruned sum approximates $\operatorname{Tag}(h, w)$ with exposed gap **$\Omega(nw)$**!
2. **Pack surviving traffic into shorter calls:** Every surviving term obeys $\sum_{t>0} (\lambda y + t^p) \le 11n$. Split each positive-scale link into chunks of width $w' = \lceil Y w \rceil$ (with $T = 2^{-W}$ and $Y = T^p$), pack groups into dyadic supergroups, and use compaction graphs to route active chunks into physical modules running **shorter tagged calls** $\operatorname{Tag}(h', w')$ with $h' = Th + o(h) < h$!
   - Control (verifying the RAM routing trace + tag permutation validity) uses only a bounded number of width-$h$ control calls of total size $O(n\operatorname{polylog} h)$.

---

## 4. Engine 3: The Width-Profile Induction Trap

Define the **width profile** $r(a)$ (for $a \ge 1$) as the infimum of exponents $r$ such that $\operatorname{Tag}(h, \lceil h^a \rceil)$ admits exposed approximations of size $O(nw h^r)$ and gap $\ge n 2^{-C(\log 2h)^2}$. Write:
$$r_* = r(1) \quad (\text{our target at } w = h!), \qquad r_\infty = \inf_{a \ge 1} r(a).$$

Notice we have **two opposing bounds** relating narrow payloads ($a = 1$) and wide payloads ($a > 1$):

1. **From Wide $\to$ Narrow (`prop:tag-width-packing` — Stable Radix Packing):**
   Implement $\operatorname{Tag}(h, h)$ via a **stable radix sort** with digit length $k_0 = \lfloor h^{1/a} \rfloor$ ($O(h/k_0) = O(h^{1 - 1/a})$ passes!):
   - Within each block of $2^{2k_0}$ slots, sort on the current digit using amplified block calls of address length $l \approx 2k_0$ and width $O(h) \approx l^a$ (costing overhead $h^{r(a)/a}$ per pass!).
   - Align digit runs into **wide packs** of $P \approx h^{B-1}$ records (so every real record in a pack shares the same digit!) and sort the *packs* using one wide call at width $O(hP) \approx h^B$ (costing overhead $h^{r(B)}$ per pass!).
   - Multiplying by $O(h^{1 - 1/a})$ passes and taking the infimum over $B > 1$ proves:
     $$r_* \le 1 - \frac{1}{a} + \max\bigl\{r(a)/a,\, r_\infty\bigr\} \qquad \forall\, a > 1!$$

2. **From Narrow $\to$ Wide (Strong Induction on $h$ via Engine 2):**
   For **any** smooth barrier function $u: [1, \infty) \to (0, \infty)$ with $u(1) > r_*$ and $0 \le -u'(a) < 1$ (eventually constant), strong induction on $h$ using `lem:tag-shorter` + `lem:tag-amplification` proves:
   $$r(a) \le u(a) \qquad \forall\, a \ge 1!$$
   *(Why does $-u'(a) < 1$ suffice? Because when a child call scales address length by $T$ and width by $Y = T^p$, its relative per-slot cost scales as $T^{u(a) + ab} Y^{1 - b}$, and $u(a) + (a - 1)b > 0$ lets us pick $p > 1$ close to $1$ so the total child cost drops below $\epsilon$!)*

3. **Closing the Trap ($r_* = 0$!):**
   Suppose for contradiction that $r_* > 0$! Choose a slope $b_0 \in (1 - r_*, 1)$ and a smooth barrier $u(a)$ that drops linearly at slope $-b_0$ on $[1, 1 + t]$ and flattens out to a plateau $r_*/3$ (so $r_\infty \le r_*/3$):

![Closing the width-profile induction trap to force r_* = 0](../../figures/fig_3_5_width_profile_trap.png)

   Plug $a = 1 + t$ into the Stable Radix Packing bound:
   - The plateau term gives $\frac{t}{1+t} + \frac{r_*}{3} < r_*$ (for small $t$).
   - The linear-drop term gives $\frac{t + u(1+t)}{1+t} = \frac{t + r_* + e_0 - b_0 t}{1+t} < r_*$ (because $b_0 > 1 - r_*$!).
   - Thus $r_* < r_*$—**contradiction!** Hence **$r_* = 0$**, proving Theorem 3.9! $\blacksquare$

---

## Exercises

1. **Check the trap algebra:** Take $r_* = 0.6$, $b_0 = 0.72$, $e_0 = 0.04$, $t = 0.45$ (the exact values plotted in Figure 1!). Compute $1 - \frac{1}{1+t} + \frac{u(1+t)}{1+t}$ and $1 - \frac{1}{1+t} + \frac{r_*}{3}$ and verify that **both** are strictly less than $0.6$!
2. **Why $w \ge h^{1+\kappa}$ is needed for pruning:** Explain why pruning fails directly at $w = h$: the selector-sum penalty is $O(nh\operatorname{polylog} h)$, which is *larger* than $nw = nh$ when $w = h$, whereas for $w = h^{1+\kappa}$ we have $nh\operatorname{polylog} h = o(nw)$!
