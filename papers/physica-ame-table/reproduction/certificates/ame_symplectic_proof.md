# Symplectic Terwilliger SDP Proof & Certificate Note

## 1. Derivation of $\alpha_{\mathrm{symp}}$ for $Sp(4, \mathbb{F}_2) \wr S_n$ ($d=4$)
On the $15$ non-identity $2$-qubit Hermitian Pauli matrices, commutation defines the strongly regular graph $\mathrm{SRG}(15, 6, 1, 3)$ with adjacency eigenvalues $6$ (on $V_0$, dim $1$), $-3$ (on $V_1$, dim $5$), and $1$ (on $V_2$, dim $9$). Splitting an overlap site index set into three sub-relations $p$ (equal), $t_c$ (commuting distinct), and $t_a$ (anticommuting) diagonalizes local $16 \times 16$ matrices inside the Terwilliger scheme:
- On $V_0$: eigenvalues are $1$ (on $p$), $6$ (on $t_c$), $8$ (on $t_a$).
- On $V_1$: eigenvalues are $1$ (on $p$), $-3$ (on $t_c$), $2$ (on $t_a$).
- On $V_2$: eigenvalues are $1$ (on $p$), $1$ (on $t_c$), $-2$ (on $t_a$).

Tensoring across $n$ sites and coupling to the normalized Johnson–Terwilliger kernel $\beta_{\mathrm{norm}}(i-a, j-a, k-a, n-a, t-a)$ where $a = a_1 + a_2$ gives exact $(a_1, a_2, k)$ irrep blocks of dimension $m = |\{w \in \mathrm{valid}: k \le w \le n + a - k\}|$ with multiplicity $\binom{n}{a_1, a_2, n-a} 5^{a_1} 9^{a_2}\bigl(\binom{n-a}{k-a}-\binom{n-a}{k-a-1}\bigr)$.

## 2. Pure-Stdlib Farkas Dual & `LDL^T` Certification
In `witnesses/verify_ame_table_20261201.py` (`python3 -I -B -O`):
- `[CHECK 5]` independently reconstructs all constraints of `AME(7,2)` (`d=2, q=4`, $(t-p)\text{ odd}=0$, triple-perm) and checks that the `15` active dual cuts $(v_r, w_r \ge 0)$ and `23` equality duals $y_{\mathrm{eq}}$ satisfy $\sum w_r = 1$, $\|A_{\mathrm{eq}}^T y_{\mathrm{eq}} - \sum w_r c_r\|_\infty = 6.51 \times 10^{-19}$, and dual refutation gap $-(\sum w_r c_{0,r} + y_{\mathrm{eq}}^T b_{\mathrm{eq}}) = +2.779656 \times 10^{-6} > 0$.
- `[CHECK 6]` independently reconstructs all `170` variables, equality constraints, and `188` $(G, G^c)$ blocks of `AME(8,4)` ($d=4, N=8$), verifies $\|A_{\mathrm{eq}} u - b_{\mathrm{eq}}\|_\infty = 4.41 \times 10^{-16}$, and executes exact pure-Python `LDL^T` decomposition on every $B_r + 10^{-6} I$, achieving minimum pivot $9.717 \times 10^{-7} > 0$.
