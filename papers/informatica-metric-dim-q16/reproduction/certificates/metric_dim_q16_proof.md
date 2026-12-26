# Proof & Structural Certification Note — Hypercube Metric Dimension $\beta(Q_{16}) \in \{9, 10\}$

## 1. Detecting-Matrix & Normalized Ternary Kernel Formulation
By Sebő–Tannier (2004), Lu–Ye (2022), and Cohen (2026, Lemma 2 & Proposition 3), a subset $R = \{v_1,\dots,v_q\} \subseteq \{0,1\}^n$ resolves $Q_n$ iff the sign matrix $W \in \{-1,+1\}^{q \times n}$ with $W_{ij} = 1 - 2(v_i)_j$ satisfies $W z \ne 0$ for all nonzero $z \in \{-1,0,1\}^n$, equivalently all $2^n$ column subset sums in $\mathbb{Z}^q$ are pairwise distinct. Multiplying each column by $W_{1,j}$ normalizes row 1 to all $+1$, indexing columns by $2^{q-1}$ types in $\mathbb{F}_2^{q-1}$ and restricting kernel collisions to balanced sets $|A|=|C|$.

## 2. Benchmark & Certificate Verification
- **SAT Optimal Witnesses ($Q_3..Q_{10}$):** Exact resolving matrices certified at optimal $q = 3,4,4,5,6,6,7,7$ (`mitm_ternary_collisions == 0`).
- **Cohen Appendix A.1–A.4:** Independently verified via 64-bit packed meet-in-the-middle ternary kernel search (`9x15`, `13x24`, `14x26`, `15x29`: `0` nonzero kernel vectors across $3^{15}, 3^{24}, 3^{26}, 3^{29}$ candidates). Extending `A1_9_15` by any single normalized column in $\mathbb{F}_2^8$ fails for `256/256` choices (`min_collisions = 8`), while normalizing `A1_9_15` so row `1` is all `+1`, appending `+1` to rows `1..9`, and adding row `10 = [+1^{15}, -1]` forces $2 z_{16} = (\mathrm{row}_1 - \mathrm{row}_{10})\cdot z = 0$, certifying an explicit **`10x16`** witness (`65,536` distinct subset sums; dropping row `10` fails `NEGCTRL`). Packed C MITM SA (`350,208` iterations) reduced `9x16` to **`6` ternary collisions (`3` antipodal pairs out of `43,046,721`)**.

## 3. Machine-Checkable `DRAT`/`LRAT` Lower Bounds (`Q_3..Q_9`)
Breaking translation symmetry (`c_0 = 0`), column order (`c_0 < c_1 < ...`), and for $q \ge 5$ the `Stab(row 1)` binary canonical form (`c_1 = 2^w - 1`), `kissat --plain` refutes every $q = \beta(Q_n) - 1$ instance for $n \in \{3..9\}$:
- `md_2_3:1`, `md_3_4:5`, `md_3_5:3`, `md_4_6:37`, `md_sym_5_7:492`, `md_sym_5_8:407`, and `md_sym_6_9`: all 7 CNF encodings match deterministic reconstruction clause-for-clause, pass `drat-trim s VERIFIED`, and `Q_3..Q_8` replay cleanly in pure Python `LRAT`.

## 4. Third-Party Read–Faradžev Replication & `9x16` Frontier Measurement
Under `Stab(row 1) = (\mathbb{Z}_2)^{q-1} \rtimes S_{q-1}` + monotone & lookahead capacity pruning (`q16_orderly.c`):
- `5 x 6`: exact `13` canonical solutions (`0.000s`, Cohen Table 2).
- `7 x 11`: exact `0` solutions in `27,314` lookahead-pruned nodes (`8.073s`).
- `8 x 14`: depth `1..6` frontier `(1, 6, 18, 143, 1054, 11031)` (`3.942s`, matching Cohen Table 1 `(1,6,18,143,1082,11364)` with tighter lookahead); Knuth `5,000`-sample estimate below `d=5`: `2.188e+07 ± 7.635e+06`.
- `9 x 16`: exact depth `1..6` canonical frontier **`(1, 7, 26, 284, 3434, 65693)`** (`183.55s`), with `250`-sample Knuth tree-size estimate below `d=5`: **`3.919e+10 ± 2.804e+10`** (`max_sample = 6.523e+12`), leaving global `β(Q_{16}) in {9, 10}` honestly `OPEN`.
