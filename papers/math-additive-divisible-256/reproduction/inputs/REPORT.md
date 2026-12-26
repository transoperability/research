# MATH: Resolution of $1297$ and $1299$ for $(q, h, \Delta) = (2, 6, 256)$ via Pairwise-Skew Dual Subspace Packing (`arXiv:2611.41770v1`)

## 1. Main Theorems Solving Open Problem 1 of `arXiv:2611.41770v1`

In `arXiv:2611.41770v1` (*Divisible additive codes*), Open Problem 1 asks:
> *"Are $1297$ and $1299$ lengths for $(q,h,\Delta)=(2,6,256)$?"*

These two integers (`1297` and `1299`) are the **only** unresolved minimal generators among all $11$ minimal generators ($9$ previously realized) of $\mathcal{N}_2^{256,6}$ for $(q, h, \Delta) = (2, 6, 256)$ (`Corollary cor_gens_qhj`, $j=2$). By Proposition `prop_qh2_packing` (`q = 2, h = 6, b = 1`, $\vartheta = 11$, $\beta = 2^6 + 1 = 65$), finding $16$ subspaces $W_1, \dots, W_{16}$ of codimension $2$ in $B^* = \mathbb{F}_2^7$, $\beta_1$ punctured $3$-spaces $(\pi_s, P_s)$ (`6` points each), and $65 - \beta_1$ lines $L_t$ (`3` points each) with
$$\ell(x) := 2 \cdot \#\{j : x \le W_j\} + \#\{s : x \le \pi_s,\, x \ne P_s\} + 2 \cdot \#\{t : x \le L_t\} \le 11$$
for every $x \in \mathrm{PG}(6, 2)$ proves that $2\cdot 2^{9} + 2^{8} + 16 + 2a + 1 = 1297 + 2a$ (`a \in \{0, 1\}`) are lengths of $256$-divisible faithful additive codes over $\mathbb{F}_{2^6}$.

### Theorem 1 (Resolution of $1297$ and $1299$ for $(q, h, \Delta) = (2, 6, 256)$)
Both **`1297` and `1299`** are lengths of $256$-divisible faithful additive codes over $\mathbb{F}_{2^6}$, completing the classification of all $11$ minimal generators of $\mathcal{N}_2^{256, 6}$ (`C1 + C2`).
- **Explicit Witness in $\mathrm{PG}(6, 2)$ (`127` points):** Using `witnesses/divisible_2_6_256_witness_20261202.json`:
  - `16` codimension-$2$ subspaces $W_1, \dots, W_{16}$ (`dimension 5`, each `31` points, defined as $W_j = L_j^\perp$ for $16$ pairwise-skew lines $L_j$ in $\mathrm{PG}(6,2)$) satisfy $\max_x \#\{j : x \in W_j\} = 5$ (`histogram 0:5, 1:10, 2:4, 3:4, 4:54, 5:50`).
  - `37` punctured Fano planes ($\dim \pi_s = 3$, $\pi_s \setminus \{P_s\}$ of size `6`, weight `1`) and `28` lines ($\dim L_t = 2$, size `3`, weight `2`) give $\beta_1 + (\beta - \beta_1) = 37 + 28 = 65 = \beta$.
  - Every point $x \in \mathrm{PG}(6, 2)$ satisfies $\ell(x) \le 11$ (`max_ell = 11`, total weight $\sum_x \ell(x) = 1382 \le 1397 = 127 \cdot 11$, exact remaining slack $= 15$).

### Theorem 2 (Second-Moment Minimum & Constant-Slack Identity for All $h \ge 3$)
Let $W_1, \dots, W_{16}$ be any $16$ subspaces of codimension $2$ in $B^* = \mathbb{F}_2^{h+1}$ ($h \ge 3$), and write $c(x) = \#\{j : x \le W_j\}$ for $x \in \mathrm{PG}(h, 2)$:
1. **Cauchy–Schwarz Second-Moment Minimum:** Since $\dim(W_j \cap W_k) \ge h + 1 - 4 = h - 3$, every distinct pair shares at least $2^{h-3} - 1$ points (`codimension 4`). Hence
   $$\sum_{x \in \mathrm{PG}(h,2)} c(x)^2 = \sum_{j=1}^{16} |W_j| + \sum_{j \ne k} |W_j \cap W_k| \ge 16(2^{h-1}-1) + 240(2^{h-3}-1) = 38\cdot 2^h - 256,$$
   attaining equality (`2176` at $h = 6$) **if and only if all $16$ dual lines $L_j = W_j^\perp$ are pairwise skew** ($|W_j \cap W_k| = 2^{h-3}-1$ for all $j \ne k$). Our $h = 6$ witness achieves this exact theoretical minimum $\sum c(x)^2 = 2176$, with all $\binom{16}{2} = 120$ pairs intersecting in strictly `7` points.
2. **Constant-Slack Identity:** For every $h \ge 3$, the global capacity surplus of Proposition `prop_qh2_packing` at $(q, b) = (2, 1)$ is identically constant:
   $$(2^{h+1}-1)\cdot 11 - \Bigl(16\cdot 2(2^{h-1}-1) + (2^h+1)\cdot 6\Bigr) = 15,$$
### Obstruction for the same packing in projective dimension at least eight

If $h\ge8$, let $U$ be the vector intersection of the first two indexed codimension-two subspaces and put $d=\dim U$. Then $d\ge h-3\ge5$. Each of the fourteen remaining subspaces meets $U$ in dimension at least $d-2$. Counting their incidences with nonzero vectors in $U$ gives at least $14(2^{d-2}-1)$ incidences. Each point already belongs to two subspaces, and the load bound gives $c(x)\le5$, so there are at most $3(2^d-1)$ further incidences. The lower bound exceeds the upper bound by $2^{d-1}-11>0$. This excludes the packing of Proposition B.6 at $(q,b)=(2,1)$ for $h\ge8$. The packing in dimension seven is left open here.

---

## 2. Exact Pure-Stdlib Verification Summary

Executed `/usr/bin/python3 -I -B -O verification/verify_divisible_256_20261202.py` (`0` asserts, `0` floats):
- **Positive Controls (`2`):** Verifies the paper's `prop_qh2_packing` $(2, 5, 1) \to \{657, 659\}$ baseline parameters (`slack = 15`) and checks subspace axioms for standard $\mathrm{PG}(6,2)$ flats.
- **Exact Algebraic & Witness Checks:**
  - Independently validates from `witnesses/divisible_2_6_256_witness_20261202.json`: `16` codim-2 subspaces (`rank 2` orthogonal lines, `31` points each, `max_c = 5`, second moment `= 2176`, all `120` pairs `== 7`), `37` exact punctured Fano planes (`F_2`-closed `7`-sets minus `P_s`), `28` exact lines (`p1 ^ p2 == p3`), and $\max_{1 \le x \le 127} \ell(x) = 11 \le 11$ (`sum_ell = 1382`, `slack = 15`).
  - Verifies the constant-slack identity $= 15$ and second-moment minimum $38\cdot 2^h - 256$ for all $h = 3..20$.
- **Negative Controls (`3`):** Mutating a line (`x1^x2 != x3`), filling a puncture (`Fano` size `7`), and doubling one $W_j$ (`max_ell > 11`) are all caught and rejected.
