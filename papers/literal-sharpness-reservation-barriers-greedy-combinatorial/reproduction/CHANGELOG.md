# Changelog

## 1.0.2 — January 1, 2027
- **Release version bump from public 1.0.1:** Renamed candidate from `1.0.1-rc1` to `1.0.2` (folder, PDF and ZIP filenames, `CHANGELOG.md`, `CITATION.cff`, `README.md`, and manuscript date line) because the public version is already `1.0.1`. No mathematical statements, proofs, or verifier code changed relative to `1.0.1`.

## 1.0.1 — December 31, 2026
- **Value encoding fix (Theorems 1–2):** Replaced the v1.0.0 bundle-parity completion with value encoding `bundle((floor(1/w_min) mod (2^m - 1)) + 1)` and a strictly non-redundant singleton bid `<{g}, delta>` with `{g} != s_f`, eliminating the Section 2 redundant-bid deletion failure. Added the explicit `m = 3` counterexample explaining why v1.0.0's completion failed.
- **Attribution fixes:** Corrected `G^xor` exact RAT-degree `n - 2` citation to Theorem 4.4 (Theorem 4.1 is the upper bound `<= n - 2`); added Bu, Song, and Tao (Artificial Intelligence 2023, arXiv:2104.07387); removed unverified `J. ACM 2009` from Lavi, Mu'alem, and Nisan (kept FOCS 2003, pp. 574–583).
- **Theorem 2 bound fix:** Tightened `delta_0` by `m^l` and updated the critical-price increment bound from `delta` to `delta * m^l`.
- **Scope narrowing:** Restricted negative answers to the two literal Proposition 5.1 questions in Section 9 Open Problem (2) and Remark H.4; marked weak-IIA necessity and Section 5.1 grounded menus explicitly open.
- **Theorem 3 & Corollary 1:** Clarified no reservations on `K`/`K^(t)`, `G^res` pruning, generic `xi`, `tau` upper-bound omission strengthening safety, `K`-grant/`x = empty` steps, and promoted the relaxed cap `|x| <= c|s_f|` (`c > 1`, `m > c + 2`) to Corollary 1.
- **Verifier hardening:** Added strict CLI argument validation (exit code `2`), fixed reservation-exception pricing to `tau`, added value-encoding non-redundancy checks and Corollary 1 cap checks, and clarified Lean 4 scope and polynomial bit-length complexity.

## 1.0.0 — December 31, 2026
- Initial public release.
