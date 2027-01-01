# Changelog

## 1.0.3 (January 2, 2027)
Post-release review delta from 1.0.2 (`https://doi.org/10.5281/zenodo.25868878`):
- **Section 1 (LP model definition):** Defined `\epsilon_K(f)`, clarified `\mu_h` as total mass uniform on the Hamming-weight `h` row, completed the multilinear reduction from general strategies `(g,h)` to weight-symmetric representatives, and explicitly stated that choosing `B` uniformly at random among `k`-subsets is essential so that weight-row errors equal worst-input errors (with fixed-split counterexamples noted for `AND_4` and `MAJ_6`). Replaced "all 1368 deterministic bipartition strategies" with "all 1368 weight-symmetric representatives" in the text and Table 1 caption. Clarified the Svetlichny (1987) hybrid model vs. Bancal et al. (2013) and reminded readers that `MAJ_6 = TH_{6,3}`.
- **Theorem 4 (`AND_5` primal restoration):** Restored the explicit six-strategy `AND_5` primal mixture with weights `(166, 830, 42, 11, 155, 92)/1296` certifying `\epsilon_{\{1,2\}}(AND_5) = 83/648` (dropping the unverified identity claim to Protocol `\mathcal{P}_2`), and added a self-contained proof environment closing Table 1.
- **Section 3 (dual feasibility proof):** Added the complete proof that the `(n-1,1)` dual vector `\mu` is dual feasible with value `(2^{n-1}-1)/D_n` for all `n >= 3`.
- **Theorems 1 and 2 (self-contained proofs):** Added the self-contained `(n-1,1)` upper bound `1/4` via `f(x)=f(y,0) xor x_i D_i f(y)` and restored the general `n >= 2` parity-decomposition proof of `\epsilon_K(Q_n) = 1/4` for every nonempty `K`.
- **Proposition 5(2) and Open questions:** Separated the 4-pair evaluation of (2) from the 9-pair evaluation of (1), noted `r=0` is unrealized at `m=1`, trimmed the Abstract under 200 words, added an Open questions section, and removed the page-1 own version DOI line (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).
- **Verifier (`verify_nonlocality.py`):** Removed hardcoded `p2_rows` and derived `AND_5` row errors directly from the six explicit strategies via `check_mixed_weight_primal`; added `(n-1,1)` dual feasibility verification for `n=3..10`; updated stale comments.
- **Packaging:** Aligned archive folder name (`multipartite-nonlocality-1.0.3`), `README.md`, `CITATION.cff`, and `SHA256SUMS`.

## 1.0.2 (January 1, 2027)
- Released as 1.0.2 (`10.5281/zenodo.25868878`).
- Proposition 5(1) proof: Replaced combining-slash notation with explicit sets `[s in {1,2}]` and `[r in {1,2}]` and listed the exact failing strategies for all 9 `(r,s)` pairs (weighted error `2/8 = 1/4` on every pair); specified `m >= 1` for both balanced primal families.
- Theorem 1: Clarified `Inf_i(f)` notation with `\neq` and plain-word explanation plus citation to O'Donnell (2014).
- Proposition 3 (`prop:sk`): Removed artificial `n <= 14` restriction; added the complete counting proof and exact factorization `Delta(n,k) = (2^{k-1}-1)(2^{n-k}-2(n-k))` for all `n >= 4` and `2 <= k <= n-2`.
- References & verifier: Added Svetlichny (1987), Bancal et al. (2013), Popescu-Rohrlich (1994), and O'Donnell (2014); tightened `verify_nonlocality.py` CLI parsing so out-of-range `--negative` values exit with code 2.

## 1.0.1 (January 1, 2027)
- Replaced the vacuous influence interval with the exact 3-bit error partition (`1/4`, `0`, `3/16`) with proof.
- Added multilinear reduction, `TH_{n,t}`/`AND_n`/`MAJ_6` definitions, `(n-1,1)` `AND_n` dual, `AND_4`/`MAJ_6` matching primals, and extended verifier.

## 1.0.0 (January 1, 2027)
- Initial release.
