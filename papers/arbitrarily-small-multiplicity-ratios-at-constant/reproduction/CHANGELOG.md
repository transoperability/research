# Changelog

## Version 1.0.4 (December 2026)

Following post-release review of Version 1.0.3 (`doi:10.5281/zenodo.25588014`), this release corrects three proof-step justifications and aligns package records with exact built-file sizes and digests while leaving all theorem statements, Table 1, Figure 1, and `verify_smallratio.py` unchanged:

1. **Theorem 3.1(2) ($q_C \in \{5, 6\}$ interval counts)**: Replaced the single-block intersection phrasing with the exact residue-class argument (an interval of length $\max(X_L) < \mu$ meets each residue class modulo $\mu$ at most once even if it straddles two consecutive blocks).
2. **Theorem 3.1(4) ($K$-lifting high-background check)**: Listed both block-$0$ height-$2$ column families above $h$---the wrap buffers $\mu - x$ ($x \in X_L$) and the paired background columns in $(\mu + 2 - W, \mu - 1]$---all of which are at least $\mu - M > h + M + 1$.
3. **Theorem 4.1(3) ($M_0$ maximality carry check)**: Separated $b = j_0\mu + u_0 = r_0$ (carry $c = 0$, $r + r_0 = m - x \in X_R$ of height $1 < 4$) from the $c = 1$ summands $b \in \{j'\mu + u_0 \,(j' > j_0),\, j'\mu + v_+' \,(j' > j_0),\, X_R\}$.
4. **Package records**: Refreshed `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and `SHA256SUMS.txt` directly from the compiled Version 1.0.4 archive files.

## Version 1.0.3 (December 2026)

Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25586133`), this release corrects six proof details and aligns package metadata while leaving all theorem statements, Table 1, Figure 1, and `verify_smallratio.py` unchanged:

1. **Abstract precision**: Replaced the overbroad block-duplication phrase with the exact run-cancellation statement of Theorem 2.1(3) and family-specific $k$-invariance.
2. **Lemma 3.2 ($k = 1$ wrap bounds)**: Corrected the $k = 1$ wrap inequalities to $H(v) \le 4$ for $X_L, S_2$ and $H(v) \le 3$ for $D^+$.
3. **Theorems 3.1(2) and 4.1(2) ($C^* = 6m$ density bound)**: Added the one-line $\frac{5}{8}m$ density justification and tightened the $q_C \in \{4, 7\}$ ordered-pair bound to $|H^{-1}(2)| + 2|H^{-1}(\{0,1,4,5\})| < \frac{7}{8}m < m - d$.
4. **Theorem 4.1(3) ($u_- + (\mu - 2)$ height check)**: Corrected the target column and height verification to column $u_- - 2$, where $H = 3 < H(r) + H(a) = 4$, in block $j_0 + j' + 1 > j_0$ when no wrap occurs (a wrap yields $c = 1$, already excluded).
5. **Theorems 3.1(4) and 4.1(4) ($K$-lifting and $k$-invariance)**: Replaced the $K$-lifting count with the exact shadow-shift column-class proof ($w_h$ and $w_{h+M+1}$ in the odd family; $w_{u_0-M_2-1}$ and $w_{u_0+M_2+M+1}$ in the even family), and replaced the $k \ge 3$ invariance argument with a complete left-endpoint and boundary-regime proof valid for every Sidon set $B_q$ and every odd $k \ge 3$.
6. **Proposition 4.2(2) and metadata alignment**: Added the explicit $q = 0$ minimal-generator breakdown ($e(S) = 17 + 2K$, $t(S) = 16 + 2K$), removed placeholder version DOI strings from `main.tex`, `CITATION.cff`, and `README.md`, standardized the Page 1 author block, and updated `RUN_RECORD.md` and `SHA256SUMS.txt`.

## Version 1.0.2 (December 2026)

Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25548350`), this release completes all remaining proof details, bibliographic DOIs, and package manifest alignment while leaving all theorem statements, Table 1, and Figure 1 intact:

1. **Theorem 2.1(3) run-cancellation bounds**: Added the missing index bounds $j_1 < j \le j_2$ (decomposable) and $j_1 \le j < j_2$ (non-maximal).
2. **Lemma 3.2 Target $H(r) = 5$ step-drop check**: Replaced the parenthetical remark in $u_a + u_b = \mu + 2$ with the exact case analysis ($H(a) + H(b) = 6$ for $a = s \in S_2$, $H(a) + H(b) = 5$ for $a = j_a \mu + \delta$ with $1 \le j_a \le k - 2$, and no $c = 0$ partner for $a = (k - 1)\mu + (\mu + 2 - \delta)$).
3. **Theorem 4.1 complete Kunz closure and duality proof**: Supplied all Kunz subadditivity cases (A)–(D) with midpoint-coupled wrap checks and the explicit $C^* = 6m$ duality and maximality proof over $U = \{0, r_0\} \cup X_L \cup X_R$ and $T_{\mathrm{even}} = T \cup M_0$.
4. **Center uniqueness, override disjointness, $k$-invariance, and $q = 0$ definition**: Added quantitative uniqueness proofs for $C^* = 6m$ in Theorems 3.1(2) and 4.1(2), interval-separation proofs for override disjointness after Definitions 3.1 and 4.1, the explicit $q^2$-for-$q^2$ wrap transfer for $k = 1 \to 3$ and endpoint-by-endpoint $K$-lifting proof, the explicit $q = 0$ formula in Proposition 4.2(2), the Sidon-set existence citation in Corollary 4.3, a brief Kunz-polyhedron contrast in Section 1, a $\gcd(w_1, m) = 1$ remark in Section 2, and a runtime note for `--full` in Section 5.
5. **Bibliography and manifest alignment**: Added verified Zenodo DOIs for the four 2026 references (`doi:10.5281/zenodo.25473471`, `doi:10.5281/zenodo.25479852`, `doi:10.5281/zenodo.25474109`, `doi:10.5281/zenodo.25554357`), cleaned PDF metadata keywords, and standardized the checksum manifest to `SHA256SUMS.txt` and build record to `RUN_RECORD.md`.

## Version 1.0.1 (December 2026)

- Post-release proof repairs in Lemma 3.2, Theorem 3.1, and Theorem 4.1, plus `--negative` verifier mode (`doi:10.5281/zenodo.25548350`).

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25480407`).
