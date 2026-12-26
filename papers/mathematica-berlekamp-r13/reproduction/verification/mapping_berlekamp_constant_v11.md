# Definition Mapping: MATHEMATICA_BERLEKAMP_R13 v9 (`314 / 46^{3/2} = 1.00645238`)

STATUS: COMPLETE

## Target Problem & Exact Domain Mapping
- **Problem (`MATHEMATICA_BERLEKAMP_R13`):** Non-asymptotic universal Gale–Berlekamp / Bennett switching-network constant $C^* = \sup_{n \ge 1} G(n) / n^{3/2}$, where $G(n) = \min_{M \in \{+1,-1\}^{n \times n}} \max_{x \in \{+1,-1\}^n} \|M x\|_1 = n^2 - 2 R(n)$.
- **v9 Global Bound Proven (`Lean 4.35.0 Init` + zero-solver pure stdlib Python):**
 $$46^3 G(n)^2 \le 314^2 n^3 \quad \Longleftrightarrow \quad \frac{G(n)}{n^{3/2}} \le \frac{314}{46^{3/2}} \approx 1.0064523805 \quad \forall n \ge 1.$$
- **Cross-Reference of New Witness Matrices & Exact Operators:**
 - `n = 23` ($M_{23} = P_1(23)[1:, 1:]$): Hadamard `H_{24}` 1-deletion; column sums $= +1$ force $v_j \equiv 1 - 2w(x) \pmod 4$ identically across all $23$ coordinates; Parseval energy $\sum v_j^2 \le 551$ allows at most one defect in $\{-7, +1, +9\}$ at $T = 111$, and all 47 LPs fail via integer Farkas duals (`n23_1del`), proving $G(23) \le 109$.
 - `n = 50` ($P_2(\mathbb{F}_{25}) \setminus \{0,1\}$): 2-deletion of $52 \times 52$ Paley-II matrix has exact column-sum split (`25` cols $\equiv 0 \pmod 4$, `25` cols $\equiv 2 \pmod 4$), locking $\sum |v_j| \equiv 2 \pmod 4$; discrete quadratic inequality $t^2 - 14 t + 48 \ge 0$ forces $\sum |v_j| \le \lfloor 5000/14 \rfloor = 357$, hence $\sum |v_j| \le 354$.
 - `n = 85` ($H_{88} = H_2 \otimes P_1(43)$, del `(0,44,1)`), `n = 93` ($H_{96} = H_2 \otimes P_1(47)$, del `(0,48,1)`): 3-deletion + Thm I ($\ge 21$, $\ge 23$ entries in $\{3,5\} \pmod 8$) with budget $< 120$, resolved by `4` and `766` exact integer Farkas duals (`G(85) \le 787`, `G(93) \le 901`).
 - `n = 89` ($W(23)$, del `(0,23,46)`), `n = 105` ($W(27)$, del `(0,27,54)`): 3-deletion from SageMath/Đoković Williamson Hadamard matrices with parity defect $=1$ and budget $< 120$, resolved by `74` and `292` exact integer Farkas duals (`G(89) \le 843`, `G(105) \le 1081`).
 - `n = 101` (`A_101` from $T_{104} = H_2 \otimes P_2(\mathbb{F}_{25})$ del `{0,52,1}`): paired-energy DP (`d=1, d=2`) proves all complementary $(s, 50-s)$ configurations exceed budget $B=83$ (min pair cost $= 123 > 83$), proving $G(101) \le 1019$.
 - `n = 129` ($W(33)$), `n = 153` ($W(39)$), `n = 169` ($W(43)$), `n = 217` ($W(55)$): Baumert–Hall / Williamson $4m \times 4m$ Hadamard matrices with zero-solver triple-deletion parity lock $(d_{\text{row}}, d_{\text{col}}) = (1, 1)$ verified exhaustively over all 8 sign parities and substituted into `coupled_thm_g_gub`, yielding `G(129) \le 1473`, `G(153) \le 1901`, `G(169) \le 2203`, `G(217) \le 3205`.
 - `n = 137` ($P_1(139)$ del `{0,1,2}`): Full-rank $137 \times 137$ $\mathbb{F}_2$ parity-check matrix (`nullity = 0`), strict Parseval budget $= 8$ ($\le 1$ defect), and odd-$n$ sign invariance ($11 \equiv -13 \pmod 8$) yield `0` survivors at $T = 1615$, proving $G(137) \le 1613$.
 - `n = 221` ($H_{224} = H_2^{\otimes 3} \otimes P_1(\mathbb{F}_{27})$): Explicit Hadamard witness combined with `thm_i_ub(221)` yields $G(221) \le 3293$.
- **Lean 4 Unconditional Closure (`BerlekampConstant_v9.lean`):** Pure `Init` theorem `unified_314_46_bound` covers `1..22`, `23..231` (matching `verify_berlekamp_v9.py` + `dec_gub`), `232..664` (continuous CS $G^2 \le (n+3)n^2$), and `n >= 665` ($83 \cdot 46^3 \cdot 84 \le 83 \cdot 314^2 \cdot 83$), with `[propext, Quot.sound]` (`0 sorryAx`).
