# Changelog

## 1.0.4 (2026-12-26)
- **Metadata & p. 1 header reconciliation (actually applied to `paper.tex`):** Removed brand/org terms from `pdfkeywords` (topical terms only; verified via `pdfinfo`), added `www.transoperability.org` alongside `www.transoperability.com` on p. 1, updated date/version to `December 26, 2026 Version 1.0.4`, removed own-version DOI line and raw URL-wrapping macro (keeping Concept DOI `10.5281/zenodo.25546797` and previous versions `1.0.3: 25633284`, `1.0.2: 25621749`, `1.0.0: 25546798`), and updated `CITATION.cff` and `README.md`.
- **Abstract:** Added the explicit classical-duality threshold interval `[0.0885823, 0.1069243]` after the repetition-code ceiling sentence.
- **§5 Proposition `interp-identity`:** Streamlined unused definitions (`A(x)` removed; `u(x), v(x)` noted inline as the coupled weights).
- **Clarification of v1.0.3 verifier updates:** In v1.0.3, the C99 verifier pass token was renamed from `PACKAGE39_..._C99_FLOATFREE: PASS` to `ENTROPY_REACH_C99_FLOATFREE: PASS` and `raw/EntropyReachIdentities.lean` was refreshed as a 20-theorem Lean 4 reference file (CLI not installed in the build environment).
- Renamed compiled PDF to `entropy-reach-depolarizing-1.0.4.pdf`, re-ran verification suite, and refreshed `SHA256SUMS`.

## 1.0.3 (2026-12-25)
- **§2 receiver definition fix:** Corrected `(where m = dim V^⊥ and G is a generator matrix for V^⊥)` to `(where m = dim V and G is a generator matrix for V, so eG^⊤ is the syndrome of e with respect to the checks V; the second equality is Lemma V.3 of Khodaiemehr–Feng)`. Added one-line coset-translation justification for `E_π(V) = H(e | e mod V)`.
- **§4 binary lift attribution:** Explicitly credited the 3-bit binary lift `L` to Khodaiemehr and Feng (arXiv:2612.27233v1, proof of Theorem V.13) in the Abstract, §1, and §4, clarifying that the exact binary receiver identity `D_B(S; D_q) = R_{p(q)}(L*(S))` and erasure form are new here.
- **§5 Proposition `interp-identity`:** Removed the undefined and unproved `dr_0/dx` expression, retaining `e_1(x) = 2 K^{1/4}(1 - e^{-x/4}) >= 0`.
- **§4 proof of `beta'(q) > 0`:** Replaced the invalid `3(1 - u^2) > 9/4` intermediate step with the exact split `q <= 1/2` vs `q in (1/2, 3/4)` using `u = 2q - 1 in (0, 1/2)` and `u^2/(1 - u^2) < 1/3`.
- **§3 Step 1 & §5 Lemma `wh`:** Clarified the Markov side-information step in the Csiszár hybrid sum identity and the generalized binomial decay `O(k^{-r-1})` / odd-index sum identity for `eta_r(u) - u`.
- **Abstract & §7:** Highlighted the tighter intermediate lift term `(ln 2) E[dim(S ∩ M(R'))]` (e.g., `S = <X>`, `q = 0.09`: `D_B = 0.466180`, intermediate `0.444529`, vs `H_{QEC(r^3)} = 0.355989`).
- **Metadata & archive hygiene:** Added Concept DOI to `CITATION.cff`, updated PDF metadata (`pdfauthor`, topical `pdfkeywords`), added both `.com` and `.org` links on p. 1, renamed PDF to `entropy-reach-depolarizing-1.0.3.pdf`, and refreshed `SHA256SUMS` and verification log.

## 1.0.2 (2026-12-23)
- Repackaged clean archive without any nested ZIP file inside the archive tree; refreshed `SHA256SUMS` and PDF filename.
- No mathematical statements, proofs, tables, verifier code, or verification logs changed from 1.0.1.

## 1.0.1 (2026-12-23)
- Downgraded the coupled 4-ary/1-bit-coset interpolation statement from a theorem to an exact mass-conservation identity proposition (`prop:interp-identity`), leaving the Arimoto–Rényi entropy comparison open.
- Removed unarchived `n=2,3` finite check claims for the unproved 4-ary Bhattacharyya conjecture.
- Corrected Khodaiemehr–Feng (arXiv:2612.27233v1) references to `V.x` numbering and linked `E_π, R_π` to eq. (25) via Lemma V.3.
- Fixed Lemma `wh` notation, Theorem `lift` monotonicity proof, Theorem `css` Csiszár hybrid sum identity, and Stirling constant `π_0`.
- Added Concept DOI `10.5281/zenodo.25546797` and previous version `10.5281/zenodo.25546798`.

## 1.0.0 (2026-12-22)
- Initial release (`doi:10.5281/zenodo.25546798`).
