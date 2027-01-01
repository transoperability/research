# Changelog

## 1.0.4 — January 1, 2027
- Following post-release review of v1.0.3 (`10.5281/zenodo.25742172`):
  - Replaced the `RM15_31_1_3` pairing-rank remark (`sigma = 3 > rho = 2`) with a complete Frobenius left-kernel proof over `F_2(t)` using `t, t^(2)` for `G^perp` (`sigma <= 3`) and `t^(4)` for `E_U` (`rho <= 2`), combined with the specialization lower bounds.
  - Completed Case 2 of Theorem 4 (`S != empty`, explicit `RM(0,4) cap RM(2,4)` intersection at `h = 4`, explicit `e = 0, h >= 5` handling) and scoped Corollary 1 to `h >= 4` with explicit `deg_ANF(g_0) = 0` note.
  - Added full-rank hypotheses `rank B = h` and `rank G = h + k` to Definition 1, added the 3-line Gram derivation `<g_u, g_v> = (J_k - I_k)_{uv}` in Section 4, justified `sigma >= 1` via Proposition 3 in Theorem 2, and cited Theorem 2 at the start of Theorem 3(a).
  - Fixed the triple-condition sign in Open Questions Question 2 (`sum_{a in F_2^6} g_u g_v g_w == 1`, equivalently `sum_{a != 0} g_u g_v g_w == 0`).
  - Narrowed the Table `tab:witnesses` verification sentence, replaced "explicit F_2 Farkas dual certificates" with "an F_2 Farkas infeasibility check", defined `Add(S)` and `even_by_triples` before Table `tab:quadric`, clarified the `h = 4, 5` vs `h = 6, 7, 8` Dickson-orbit scope, refined the Nezami--Haah indicator wording (`RM(r-5, r-1)`), noted the quotient pairing non-degeneracy in Theorem 3(c), and softened the asymptotic remark on Lin's branch.
  - Removed an unverified secondary deposit mention, updated cover date to `January 1, 2027`, removed trailing slash on `www.transoperability.com`, removed legacy DOI formatting macro and unminted own-version DOI from page 1 and `CITATION.cff`, and added verifier-header retention notice (`v1.0.2` headers, byte-identical scripts) and SHA-256 parity block in `README.md` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.3 — December 29, 2026
- Following post-release review of v1.0.2 (`10.5281/zenodo.25739473`), clarified in the remark on `sigma = 3 > rho = 2` for `RM15_31_1_3` that the verifier certifies `rho = 2` at three specializations and that a symbolic proof of `rho <= 2` is not given.
- Added the Crossref DOI `10.1103/physreva.81.032318` to reference `SK10` (Sarvepalli and Klappenecker, 2010).
- Updated version metadata to 1.0.3 (`CITATION.cff`, `README.md`, PDF cover and filename). Verifier scripts (`verify_triorthogonal_bounds.py`, `verify_triorthogonal_bounds.c`) and `triorthogonal_bounds.lean` are unchanged (byte-identical to v1.0.2).

## 1.0.2 — December 29, 2026
- Following post-release review of v1.0.1 (`10.5281/zenodo.25735156`), replaced the sketch in Case 2 of Theorem 4 with a complete, unconditional proof for all `h >= 4` via the `p`-invariant function `G(x) = g_0(x) g_0(x+p)` descending to `F_2^h / <p>`, showing every point in `S` lies on an odd number of zero-sum lines.
- Added Corollary 1 (`g_0(0) = 0` whenever `2 deg_ANF(g_0) < h` for `d_Z >= 4`), restricting any `h = 7, k >= 1, d_Z >= 4` code to an even number of active syndromes with odd multiplicity.
- Retained and extended the independent exhaustive Dickson-orbit certification in the Python verifier (`--extended-dickson`) through `h = 7` (1,024 forms, 0 feasible) and `h = 8` (2,560 forms, 0 feasible with and without `B^2 L = 0`).
- Fixed Table `tab:compare` row `k in {5..11}, d_Z = 3` from `3k+15 / 3k+17` to `3k+16 / 3k+18` and scoped the abstract's Li comparison to `d_Z = 3`.
- Completed bibliography corrections for `SK10`, `SJ26`, `Li26a`, `Li26b`, and `ZL26` (`Q. Zhang and W. Liu`, `arXiv:2612.29978v1`), added Wills, Jain, and Singh (`arXiv:2609.30860v1`), and explicitly attributed the Reed--Muller indicator correspondence to Nezami and Haah.
- Corrected Section 4 degeneracy handling (zero columns deleted when logical column vanishes; equal syndromes force equal logical columns), Section 3 zero-column deletion justification, Table 1 wording (`r_G(k,d_Z) <= r_2(k,d_Z)`), added Definition 1 (triorthogonality, `d_Z`, `sigma`, `rho`), explained the `J` basis choice in Theorem 1, explained the `sigma = 3 > rho = 2` upper-bound argument on `RM15_31_1_3`, and clarified the Lean 4.35.0 arithmetic-core scope and sharpness of `h`.
- Computed `P2_GRAM` quotient dimensions dynamically in both Python and ISO C99 verifiers, updated verifier docstrings and usage strings to v1.0.2 and current filenames, renamed the bundled manuscript PDF to `triorthogonal-rm-quadric-bounds-1.0.2.pdf`, and moved previous version DOIs under `identifiers:` in `CITATION.cff`.

## 1.0.1 — December 29, 2026
- Corrected bibliography titles for `Pr26` (`arXiv:2612.00424v1`) and `ZL26` (`arXiv:2612.29978`) and added Crossref DOIs for `BH12`, `CH18`, and `Griesmer60`. No theorem statements, proofs, tables, or verifier scripts changed.

## 1.0.0 — December 28, 2026
- Initial public release (`10.5281/zenodo.25733823`).
