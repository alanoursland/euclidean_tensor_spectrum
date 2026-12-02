# Exercise Solutions — Unit 0: Foundations & Orientation

---

## Chapter 0.1: Tensors as Wires and Networks

### Exercise 1 (Triangle inequality preview)
We want local linear maps $A_a, A_b, A_c$ taking $E_{ab}(2) \otimes E_{bc}(2)$ to $E_{ac}(2)$.
- Write $E_{ab}(2) \otimes E_{bc}(2) = \sum_{i=0}^1 \sum_{j=0}^1 (e_i)_a \otimes (e_i \otimes e_j)_b \otimes (e_j)_c$.
- Set $A_a = I_2$ (identity at $a$) and $A_c = I_2$ (identity at $c$).
- At site $b$, define $A_b: k^2 \otimes k^2 \to k^1$ by the bilinear contraction $A_b(e_i \otimes e_j) = \delta_{ij}$.
- Applying $A_a \otimes A_b \otimes A_c$ gives $\sum_{i,j} \delta_{ij} (e_i)_a \otimes (e_j)_c = \sum_{i=0}^1 (e_i)_a \otimes (e_i)_c = E_{ac}(2)$. Hence $E_{ac}(2) \le E_{ab}(2) \otimes E_{bc}(2)$. $\blacksquare$

### Exercise 2 (Rank sandwich)
Let $T \ne 0$ have tensor rank $R = R(T)$.
- **Lower bound $\Delta_J(1) \le T$:** Since $T \ne 0$, some entry $T_{i_1, \dots, i_r} = \alpha \ne 0$. At site $1$, apply the covector $\alpha^{-1} e_{i_1}^*$, and at each site $j \ge 2$, apply $e_{i_j}^*$. This maps $T \mapsto 1 = \Delta_J(1)$.
- **Upper bound $T \le \Delta_J(R)$:** Write $T = \sum_{s=1}^R v^{(1)}_s \otimes \dots \otimes v^{(r)}_s$. At each site $j \in J$, define the local linear map $A_j: k^R \to V_j$ by $A_j(e_s) = v^{(j)}_s$. Then $(\bigotimes_j A_j)\Delta_J(R) = \sum_{s=1}^R \bigotimes_j A_j(e_s) = T$. $\blacksquare$

### Exercise 3 (Ordinary sum vs. direct sum)
- For $U = e_0 \otimes e_0$ and $V = e_1 \otimes e_1$ in $k^2 \otimes k^2$:
  - $U + V = e_0 \otimes e_0 + e_1 \otimes e_1$ is the $2 \times 2$ identity matrix (dimensions $2 \times 2$, rank $2$).
  - $U \oplus V$ lives in $(k^2 \oplus k^2) \otimes (k^2 \oplus k^2)$ (dimensions $4 \times 4$), with $1$s at entries $(0, 0)$ and $(3, 3)$ and $0$s elsewhere (rank $2$).
- For $U = e_0 \otimes e_0$ and $V = -e_0 \otimes e_0$:
  - $U + V = 0$ (rank **$0$**!), whereas $U \oplus V$ is a $4 \times 4$ diagonal matrix with $+1$ and $-1$ in separate blocks (rank **$2$**!).

### Exercise 4 (Powers of diagonals)
$$\Delta_S(q_1) \otimes \Delta_S(q_2) = \left(\sum_{i=1}^{q_1} \bigotimes_{s \in S} e_i\right) \otimes \left(\sum_{j=1}^{q_2} \bigotimes_{s \in S} e_j\right) = \sum_{(i, j) \in [q_1] \times [q_2]} \bigotimes_{s \in S} (e_i \otimes e_j).$$
Relabeling the $q_1 q_2$ basis vectors $\{e_i \otimes e_j\}$ at each site $s \in S$ by $\{1, \dots, q_1 q_2\}$ gives $\Delta_S(q_1 q_2)$. $\blacksquare$

---

## Chapter 0.2: Strassen's Asymptotic Spectrum

### Exercise 1 (Flattening rank axioms)
Fix a nontrivial cut $J = A \sqcup B$, and let $M(T)$ be the matrix flattening of $T$ across $A \mid B$:
1. **Normalization:** $M(0) = 0$ has rank $0$; $M(1)$ is a $1 \times 1$ matrix $[1]$ of rank $1$.
2. **Monotonicity:** If $X = (\bigotimes_j A_j) Y$, then $M(X) = (\bigotimes_{a \in A} A_a)\, M(Y)\, (\bigotimes_{b \in B} A_b)^T$. Matrix multiplication never increases rank, so $\operatorname{rank}(M(X)) \le \operatorname{rank}(M(Y))$.
3. **Multiplicativity:** $M(X \otimes Y) = M(X) \otimes_{\rm Kron} M(Y)$, and Kronecker product multiplies matrix rank.
4. **Additivity:** $M(X \oplus Y) = \operatorname{diag}(M(X), M(Y))$, and block-diagonal matrices add matrix rank. $\blacksquare$

### Exercise 2 (Worse and worse on the 4-corner square)
- $U^{\otimes k}$ has cut ranks $(2^k, 1)$ $\implies G(U^{\otimes k}) = 2^{k/2}$.
- $V^{\otimes k}$ has cut ranks $(1, 2^k)$ $\implies G(V^{\otimes k}) = 2^{k/2}$.
- $U^{\otimes k} \oplus V^{\otimes k}$ has cut ranks $(2^k + 1, 2^k + 1)$ $\implies G(U^{\otimes k} \oplus V^{\otimes k}) = 2^k + 1$.
- The ratio $\frac{G(U^{\otimes k} \oplus V^{\otimes k})}{G(U^{\otimes k}) + G(V^{\otimes k})} = \frac{2^k + 1}{2 \cdot 2^{k/2}} \approx \frac{1}{2} 2^{k/2} \to \infty$ **exponentially** in $k$!

### Exercise 3 (Ordinary sum bound)
Since $T_1 + \dots + T_m \le T_1 \oplus \dots \oplus T_m$ on $S$, monotonicity and additivity of $F_S$ give:
$$F_S\!\left(\sum_{i=1}^m T_i\right) \le \sum_{i=1}^m F_S(T_i) = \sum_{i=1}^m 2^{H(T_i)/\delta(S)} \le m \cdot \max_{1 \le i \le m} 2^{H(T_i)/\delta(S)}.$$
Taking $\delta(S)\log_2(\cdot)$ of all three terms yields:
$$H\!\left(\sum_{i=1}^m T_i\right) \le \delta(S)\log_2\!\left(\sum_{i=1}^m 2^{H(T_i)/\delta(S)}\right) \le \max_{1 \le i \le m} H(T_i) + \delta(S)\log_2 m. \qquad \blacksquare$$
