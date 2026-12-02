# Notes on Part II: When There Are Too Few Euclidean Directions

Source files: `ports.tex`, `port-graphs.tex`, `ports-appendix.tex`, `catalysts.tex`, `protocol.tex`, `width.tex`.

---

## High-Level Picture of Part II

Part II begins the **proof by contradiction** of Theorem 1.2 (Existence of spectral flats of every finite dimension $d$ over every field).

1. **Field transfer & cube exclusion (`ports.tex`):** If some dimension fails over some field, then there is a **finite prime field $F$** with a **largest realized spectral flat dimension $k \ge 1$**. Consequently, the distance matrix of the corners of the Euclidean unit $(k+1)$-cube $Q_{k+1} = \{0,1\}^{k+1}$ is **uniformly excluded** (bounded away in max norm) from all Hadamard spectral spaces over $F$. (Otherwise an ultralimit + rectangle filling from Part I would build a $(k+1)$-flat!)
2. **Port graphs — Nonlinear Expanders (`port-graphs.tex`, `ports-appendix.tex`):** Cube exclusion implies $F$ "has ports": a family of bounded-degree regular graphs obeying a uniform **nonlinear Poincaré inequality** $\mathcal{V}(x) \le \gamma \mathcal{E}_G(x)$ for *every* embedding into any spectral space over $F$.
   - *How it's built:* On the finite Grassmannian $\mathcal{G}$ of $m$-subspaces of $\mathbb{F}_2^{2m}$, the CAT(0) quadrilateral inequality gives $B_m \le m B_1$. Equality would force an isometric copy of the excluded cube $Q_{k+1}$, so there is a uniform gap $B_m \le (m - \eta)B_1$. Iterating this gap via a Mendel–Naor / Reingold–Vadhan–Wigderson balanced replacement product builds bounded-degree nonlinear expanders!
3. **Borrowed wires (Catalysts) & Tagged Permutations (`catalysts.tex`):**
   - Introduces **trivalent bit networks** (tensor networks of binary indices, degree $\le 3$, counting size = tensors + wires).
   - Defines $\operatorname{Tag}(h,w)$: tests whether $n = 2^h$ tagged $w$-bit records are a permutation of a prescribed list.
   - Defines **catalytic approximation with gap $D$**: a network $X$ with data ports at the origin and $b_j$ catalyst wire pairs at $\pm e_j$ (total through-price $h_X = 2\sum b_j$) approximates $f$ with gap $D$ if
     $$H(X - f \otimes I_X) \le h_X - D$$
     on every spectral $k$-flat frame.
   - **Substitution Lemma:** Replacing $m$ exact gates by gap-$D_i$ approximations loses at most $2km$ in gap.
4. **Adaptive Probing & Routing Protocols (`protocol.tex`):**
   - Uses cube exclusion **locally**: placing $k$ catalyst pairs at $\pm M e_j$ lets you measure local displacements along all $k$ flat directions. Because no $(k+1)$-st perpendicular direction exists, a chain of moves with positive measured displacement must actually travel far; buying a short "probe" link between the chain's ends forces a strict drop in a strongly convex score $f$ (measured by its **Bregman divergence** $\mathcal{D}_f(x', x)$) that pays for the link's capacity fee!
   - When local spectral price tests *fail*, compactness + Strassen comparison yields a local exact tensor identity replacing expensive wire demands by a cheaper sum.
   - Together, this yields **Theorem (Multidirectional Routing Protocol)**: an exact ordinary-sum identity for payload matching $\otimes$ catalysts, controlled by an advised RAM, obeying a tight link-budget inequality $\sum (\lambda y + t^p) \le 10n + 2MN_c/w$.
5. **Approximate Tagged Permutations at Logarithmic Width (`width.tex`):**
   - **Theorem (Cheap Tagged Permutations):** Under the maximal-$k$ assumption, $\operatorname{Tag}(h,h)$ has a trivalent catalytic approximation of size $O(2^h h^{1+r})$ for *every* $r > 0$ (arbitrarily close to linear in the $3 \cdot 2^h h$ port count!), with huge gap $\ge 2^h 2^{-C(\log 2h)^2}$.
   - *How it's proved:*
     - **Amplification by sparse exact corrections:** In $(X + E)^{\otimes s}$, keep terms with $\le p = \lfloor s/h \rfloor$ errors; route active error slots via a bounded-degree compaction graph to exact AKS sorting networks, verifying the deterministic RAM control trace via Batcher sorting (TinyRAM style!). This amplifies the gap by $\sim s/(2h)$ at constant size overhead.
     - **Pruning the routing identity:** Discard terms spending too little on catalysts (they have low price $\implies$ small error!). Surviving terms have a tight traffic budget, recursively reducing wide-payload calls to shorter address lengths.
     - **Width-profile induction + Stable Radix Packing:** Compares wide-payload overhead $r(a)$ (at width $w = h^a$) against narrow-payload overhead $r_* = r(1)$ using stable radix sort with packed records. The two inequalities force $r_* = 0$!

---

## Key CS & Math Concepts Appearing in Part II
- **Metric Geometry / Nonlinear Functional Analysis:** Ultralimits, CAT(0) barycenters, nonlinear spectral gap / Poincaré inequalities (Mendel–Naor).
- **Combinatorics & Expander Graphs:** Grassmannian graphs, balanced replacement product (Reingold–Vadhan–Wigderson), compaction graphs.
- **Convex Optimization:** Strongly convex potentials, Fenchel conjugate $F_s(z) = \max_x \{\langle z,x\rangle - s f(x)\}$, Bregman divergence $\mathcal{D}_f(y,x)$.
- **Algorithms & Circuit Complexity:** AKS sorting networks, Batcher bitonic sort, stable radix sort, RAM trace verification (TinyRAM / zk-SNARK style memory checking!), catalytic computing (borrowed wires).
