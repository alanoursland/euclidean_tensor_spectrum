# Chapter 2.1: Copying a Common Label & Submodularity

> **Status:** `Draft`  
> **Source:** `ew.tex` (§1 & §2.1)  
> **Prerequisites:** [Chapter 1.4](../01-spectral-geometry/04-crossing-wires-and-cat0.md), [Chapter 1.1 (Zariski Closure)](../01-spectral-geometry/01-calculus-of-spectral-prices.md)  
> **Next:** [Chapter 2.2: The Mean-Width Law](02-the-mean-width-law.md)

---

## Learning Goals
By the end of this chapter, you will be able to:
- **Homogenize** any spectral flat into a translation-invariant, jointly convex, positively homogeneous price system with the same Euclidean wire distances (`lem:homogenization`).
- Prove the **Copying Inequality (`lem:submod`)**: appending a copy of an already-shared $q$-valued label to a new site $z$ costs at most $(\delta(I \cup \{z\}) - \delta(I))\log_2 q$.
- Deduce **submodularity** of $\delta$ on intersecting sets, and prove the **half-perimeter upper bound** on a triangle using Behrend's 3-AP-free set!

---

## 1. Homogenizing Prices on a Spectral Flat

A **spectral flat** of dimension $D$ is an isometric copy of $\mathbb{R}^D$ equipped with compatible spectral prices whose binary wires cost their Euclidean lengths.

A priori, on a spectral flat $\mathbb{R}^D$, the price $H(T; x)$ of a general tensor $T$ might depend on *where* in $\mathbb{R}^D$ you place it, or might not scale linearly when you dilate $x \mapsto tx$. The next lemma cleans up both issues at once:

> **Lemma 2.1 (Homogeneous Flat Prices — `lem:homogenization`):**  
> Every spectral flat $\mathbb{R}^D$ admits a compatible spectral price system with the **exact same Euclidean wire distances** in which $H(T; x)$ is:
> 1. **Translation-invariant:** $H(T; x + v) = H(T; x)$ for every common shift $v \in \mathbb{R}^D$.
> 2. **Jointly convex** in the leg positions $x = (x_1, \dots, x_r)$.
> 3. **Positively homogeneous:** $H(T; tx) = t H(T; x)$ for all $t \ge 0$.

### Proof (4 Lines!)
Embed the flat in its complete geodesic spectral extension (Theorem 1.8). Because straight segments in $\mathbb{R}^D$ are geodesics, Corollary `cor:spectral-geodesic` immediately gives **joint convexity** of $H(T; x)$.
- **Translation invariance:** Along any common translation $x + s v$ ($s \in \mathbb{R}$), $s \mapsto H(T; x + sv)$ is a convex function on $\mathbb{R}$ that is **bounded above** (by the index-transport bound from $x_1 + sv$ to all other sites, which depends only on relative differences $x_i - x_1$!). A bounded convex function on $\mathbb{R}$ must be **constant**!
- **Homogeneity:** Since $H(T; 0) = 0$ (all legs at one site), convexity makes $t \mapsto H(T; tx)/t$ **nondecreasing** and bounded above by the same transport bound. Passing to the limit $t \to \infty$ yields a positively homogeneous, translation-invariant, jointly convex price system whose wire prices stay equal to Euclidean lengths at every scale! $\blacksquare$

---

## 2. The Incremental Cost of Copying a Common Label

Suppose a tensor $T$ already carries a common $q$-valued basis label $h \in \{0, \dots, q-1\}$ at every site of a nonempty finite set $I$ (meaning its entries vanish unless all marked indices in $I$ agree). Let $T'$ be the tensor obtained by **appending one more copy** of this label $h$ at a new site $z \notin I$.

How much more can $T'$ cost than $T$?

> **Proposition 2.2 (Copying a Common Label — `lem:submod`):**  
> In *any* spectral space,
> $$H(T') \le H(T) + \bigl(\delta(I \cup \{z\}) - \delta(I)\bigr) \log_2 q.$$
> In particular, $\delta$ is **submodular on intersecting sets**: for all finite $A, B$ with $A \cap B \ne \emptyset$,
> $$\delta(A \cup B) + \delta(A \cap B) \le \delta(A) + \delta(B).$$

### How the Proof Works (Polynomial Interpolation + Quadratic Degeneration!)
If $|I| = 1$, just send $h$ along a $q$-wire from $I$ to $z$ ($\delta(I) = 0$). Now suppose $I = \{1, \dots, r\}$ with $r \ge 2$. By Field Transfer (Chapter 1.2), extend to an algebraically closed field. Our goal is to turn
$$T \otimes \Delta_{I \cup \{z\}}(L) \quad \Longrightarrow \quad T' \otimes \Delta_I(q)$$
by restriction and **degeneration** (Zariski closure!), with $L = 2r(q-1) + 1 = O_r(q)$. Notice how the extra factor $\Delta_I(q)$ on the output side accounts for the **minus sign** $-\delta(I)\log_2 q$!

1. **Enforce one linear integer equation via interpolation:**
   Keep all indices of $T$ (including $h$ at each site $j \in I$), and adjoin fresh indices $v_j \in \{0, \dots, q-1\}$ at each $j \in I$ and $g \in \{0, \dots, q-1\}$ at $z$. We impose the single equation
   $$g = h + \sum_{j=2}^r v_j - (r - 1) v_1$$
   by assigning local monomials in an indeterminate $t$: exponent $q - 1 - h + (r-1)v_1$ at site $1$, $q - 1 - v_j$ at site $j \ge 2$, and $g$ at site $z$. The coefficient of $t^{r(q-1)}$ in their product is the exact indicator of the equation! Since the total degree is $\le 2r(q-1)$, Lagrange interpolation extracts this coefficient as a linear combination of $L = 2r(q-1) + 1$ evaluations—using $\Delta_{I\cup\{z\}}(L)$ to feed the *same* evaluation point to all sites!

2. **First quadratic degeneration ($\epsilon \to 0$) forces $g = h$:**
   On the surviving support, expand $(g - h)^2 = g^2 - 2hg + h^2$ and substitute $g = h + \sum_{j=2}^r v_j - (r-1)v_1$ into the cross term $-2hg$:
   $$(g - h)^2 = g^2 - h^2 - 2h\sum_{j=2}^r v_j + 2(r-1) h v_1.$$
   **Look at the right-hand side:** because $h$ is available at *every* site $j \in I$, every single term is **local** to one site! Multiplying local basis vectors by $\epsilon^{\text{local weight}}$ multiplies each tensor entry by $\epsilon^{(g-h)^2}$. Since $(g-h)^2 \ge 0$ everywhere, sending $\epsilon \to 0$ (applying the **Zariski Closure Lemma**, Chapter 1.1!) kills every term with $g \ne h$ and keeps **only $g = h$**!

3. **Second quadratic degeneration forces $v_1 = v_2 = \dots = v_r$:**
   On the remaining support $\sum_{j=2}^r v_j = (r-1)v_1$, we have the identity:
   $$\sum_{j=2}^r (v_j - v_1)^2 = \sum_{j=2}^r v_j^2 - (r-1)v_1^2,$$
   which is *again* a sum of purely local integer weights! A second specialization $\epsilon \to 0$ retains only $v_1 = \dots = v_r$ (independent of $h$), yielding **exactly $T' \otimes \Delta_I(q)$**!

4. **Power-and-log finishes it:**
   By the Zariski Closure Lemma, $H(T') + \delta(I)\log_2 q \le H(T) + \delta(I\cup\{z\})\log_2(2r(q-1)+1)$. Applying this to $T^{\otimes m}$ (with $q^m$ labels) and dividing by $m \to \infty$ kills the $2r$ factor and proves Proposition 2.2! Finally, applying Proposition 2.2 to $\Delta_A(2)$ starting from $I = A \cap B$ and appending $B \setminus A$ one site at a time proves **submodularity**! $\blacksquare$

---

## 3. Behrend's Trick: The Triangle Half-Perimeter Upper Bound

Now we combine three wires of dimension $n$ around a triangle $\{a, b, z\}$ to prove our first sharp geometric upper bound on a 3-party shared bit:

$$\delta(\{a, b, z\}) \le \tfrac{1}{2}\bigl(d(a, b) + d(b, z) + d(z, a)\bigr).$$

![Behrend's 3-AP-free restriction on a triangle of n-wires](../../figures/fig_2_1_behrend_triangle.png)

**How it works (Strassen 1987 / Behrend 1946):**
Take $E_{ab}(n) \otimes E_{bz}(n) \otimes E_{za}(n)$, whose edge labels are $i, j, k \in \{1, \dots, n\}$. Choose a **Behrend set** $B \subseteq \{1, \dots, \lfloor n/3 \rfloor\}$ of size $|B| = n^{1 - o(1)}$ containing **no nonconstant 3-term arithmetic progression** (no $u, v, w \in B$ with $u + v = 2w$ unless $u = v = w$).
- At site $b$: keep only pairs $(i, j)$ with $j - i \in B$.
- At site $z$: keep only pairs $(j, k)$ with $k - j \in B$.
- At site $a$: keep only pairs $(i, k)$ with $k - i \in \{2w : w \in B\}$.

Because $(j - i) + (k - j) = k - i$, any surviving triple $(i, j, k)$ satisfies $u + v = 2w$ with $u, v, w \in B$, which forces **$j - i = k - j \in B$**! Thus each surviving triple is **uniquely determined** by its pair at *any* single vertex—meaning the restricted tensor is a **diagonal** $\Delta_{\{a,b,z\}}(M)$ of size $M \ge \lfloor n/3 \rfloor |B| = n^{2 - o(1)}$!

Taking prices and dividing by $\log_2 n$ as $n \to \infty$ gives:
$$(2 - o(1))\,\delta(\{a, b, z\}) \le d(a, b) + d(b, z) + d(z, a) \implies \delta(\{a, b, z\}) \le \tfrac{1}{2}\operatorname{per}(\triangle abz)!$$

Combining this with Proposition 2.2 immediately tells us: if a tensor already carries a common bit at $a$ and $b$, copying it to $z$ costs at most $\frac{1}{2}(d(a, z) + d(z, b) - d(a, b))$—and **zero** if $z$ lies on the line segment $[a, b]$!

---

## Exercises

1. **Check the local weights:** Verify explicitly for $r = 3$ ($I = \{1, 2, 3\}$) that when $g = h + v_2 + v_3 - 2v_1$, the expression $(g - h)^2$ equals $g^2 - h^2 - 2h v_2 - 2h v_3 + 4h v_1$, and assign each term to its site in $\{1, 2, 3, z\}$.
2. **Check the second degeneration:** Verify that when $\sum_{j=2}^r v_j = (r-1)v_1$, we have $\sum_{j=2}^r (v_j - v_1)^2 = \sum_{j=2}^r v_j^2 - (r-1)v_1^2$.
3. **Submodularity telescoping:** Use Proposition 2.2 to write out the full 3-line telescoping proof that $\delta(A \cup B) + \delta(A \cap B) \le \delta(A) + \delta(B)$ for finite sets with $A \cap B \ne \emptyset$.
