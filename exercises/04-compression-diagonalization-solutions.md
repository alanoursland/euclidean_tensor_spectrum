# Exercise Solutions — Unit 4: Compression, Spectral Lens & Diagonalization

---

## Chapter 4.1: Motifs and Wire-Network Compression

### Exercise 1 (Check the magic fraction $31/16$)
Sum of effective coefficients in one group:
$$\frac{1}{2} + \frac{1}{4} + \frac{5}{6} + 1 = \frac{6 + 3 + 10 + 12}{12} = \frac{31}{12}.$$
Dividing by the required group mass total $1 + r = \frac{4}{3}$ gives $\frac{31/12}{4/3} = \frac{31}{16} = 1.9375 < 2$. ✓

### Exercise 2 (Weighted Cauchy–Schwarz step)
Write $x + y + \frac{z}{3} = \frac{2}{\sqrt{3}}\left(\frac{\sqrt{3}}{2} x\right) + \frac{2}{\sqrt{3}}\left(\frac{\sqrt{3}}{2} y\right) + \frac{1}{3} z$. By Cauchy–Schwarz:
$$\left(x + y + \frac{z}{3}\right)^2 \le \left(\frac{4}{3} + \frac{4}{3} + \frac{1}{9}\right)\left(\frac{3}{4} x^2 + \frac{3}{4} y^2 + z^2\right) = \frac{25}{9}\left(\frac{3}{4} x^2 + \frac{3}{4} y^2 + z^2\right).$$
Multiplying both sides by $\frac{1}{3}$ gives $\frac{1}{3}(x + y + \frac{z}{3})^2 \le \frac{25}{27}(\frac{3}{4}(x^2 + y^2) + z^2) < \frac{3}{4}(x^2 + y^2) + z^2$. $\blacksquare$

---

## Chapter 4.2: Exact Descent with Tagged-Permutation Gates

### Exercise 1 (Lookup table size)
Each packed row has at most $\lfloor h/2 \rfloor$ bits, so the hardwired table has at most $2^{h/2} = \sqrt{N}$ entries. Since $m \ge N = 2^h$ and $a < 1$, we have $\sqrt{N} = 2^{h/2} \ll 2^h / h^a \le m / h^a$, so the table size is completely negligible compared to $O(d m / h^a)$! ✓

### Exercise 2 (Column-sort boundary window)
With $k = 4, b' = 32$: $k^2 = 16 \le b'/2 = 16$. After the two column-sort passes, any cut's unsorted window has length $\le 16$.
- If the window lies entirely inside one aligned block $[32j, 32(j+1))$, the aligned pass sorts it completely.
- If it crosses a boundary $32j$, since its width is $\le 16$, it lies entirely inside $[32j - 16, 32j + 16)$, which is one of the half-shifted blocks! Sorting the aligned blocks never disturbs elements outside the window, so the half-shifted pass resolves the crossing completely! $\blacksquare$

---

## Chapter 4.3: The Spectral Lens & Amortized Simulation

### Exercise 1 (Pythagorean excess)
$$\sqrt{a^2 + u^2} - a = \frac{(\sqrt{a^2 + u^2} - a)(\sqrt{a^2 + u^2} + a)}{\sqrt{a^2 + u^2} + a} = \frac{u^2}{\sqrt{a^2 + u^2} + a} \le \frac{u^2}{a + a} = \frac{u^2}{2a}. \qquad \blacksquare$$

### Exercise 2 (Batch size envelope $q_L = V^{o(1)}$)
At each round, $q_{i+1} = g^k d q_i$ where $g = \lceil w^{A'} \rceil = 2^{O(\log w)}$ and $d = 2^{O((\log w)^2)}$. After a fixed number $L$ of rounds,
$$\log_2 q_L = L\bigl(k \log_2 g + \log_2 d\bigr) = O\bigl((\log w)^2\bigr) = o(w),$$
so $q_L = 2^{o(w)} = V^{o(1)}$. $\blacksquare$

---

## Chapter 4.4: The Diagonal Contradiction

### Exercise 1 (Non-circularity of $A > c_0 + c_1 + c_2$)
- $c_0$ depends only on compiling the fixed universal Word RAM interpreter (independent of $A$).
- $c_1$ depends only on the fixed evaluator algorithm that simulates controller $a$ and contracts a listed network $X$ (independent of $A$).
- $c_2$ depends only on the fixed wire compressor over $F$ and trace-simulation overhead (independent of $A$).
Therefore we can fix $c_0, c_1, c_2$ first, and *then* choose $A > c_0 + c_1 + c_2$ before invoking Theorem 4.6 (`thm:collapse`)!

### Exercise 2 (Why Branch 1 ($+ I$) is essential)
If controller $a$ only had Branch 2, we would get $Z(a) = \widehat{Z}(a)$, so $Z(a) - \widehat{Z}(a) = 0$ and $H(0) = -\infty < 2RE$—which satisfies the Spectral Lens inequality with zero contradiction! Adding Branch 1 shifts the exact grid by $+I$, forcing $Z(a) - \widehat{Z}(a) = I$ whose price is the **full** $2RE = H(I)$, colliding head-on with the strict inequality $H(Z(a) - \widehat{Z}(a)) < 2RE$! $\blacksquare$
