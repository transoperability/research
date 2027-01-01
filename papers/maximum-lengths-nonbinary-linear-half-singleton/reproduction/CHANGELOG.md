# Changelog

## 1.0.2 (2027-01-01)

- **Extended exact `N_q(2) = 6` range (`23 <= q <= 43`):** Following post-release review, removed the settled open question `Is N_25(2) = 6?`, proved `N_q(2) = 6` for all nine prime powers `q in {23, 25, 27, 29, 31, 32, 37, 41, 43}` via explicit length-6 ratio-criterion witnesses and exhaustive length-7 searches for `q in {37, 41, 43}` (0 found; 22,052 / 44,349 / 63,393 DFS nodes), added `verify_mod5_len6_and_len7()` to `verify_nonbinary_half_singleton.py` (stdout `1320` bytes, SHA-256 `b8821d7e...`), updated Theorem 1 display, proof, Table 1, Key idea, Abstract, Introduction, and Open questions (`q >= 47` remaining open).

Pre-flight and polish revision over public version 1.0.1 (`doi:10.5281/zenodo.25842735`):

- **Version increment**: Incremented version from `1.0.1` to `1.0.2` (previous public versions: `10.5281/zenodo.25842735` (1.0.1), `10.5281/zenodo.25835416` (1.0.0)).
- **Proof pointers**: Added explicit `(Proved in Section 3.)` pointers at the end of Theorems 1--4 (including `thm:nq2star` and `thm:n45star`).
- **Abstract readability**: Replaced dense digit enumeration in the abstract with concise prose while preserving all exact quantitative statements in the main theorems and Table 1.
- **One-reason syntheses**: Added unifying single-sentence explanations at the end of the proofs of Theorems 1 and 4.
- **Open questions and acknowledgments**: Added a four-part `Open questions` section (`Settled`, `Open`, `Decisive step`, `Start here`) and more specific acknowledgments naming each cited contribution.

## 1.0.1 (2027-01-01)

- Public version (`10.5281/zenodo.25842735`). Added explicit credits and bibliography (`arXiv:2612.46678v1`, `arXiv:2611.21275v1`, `arXiv:2107.05699`), corrected shortening injection wording and Key idea box, added Section 3 (`Proofs`), corrected Table 1 `N_q^{RS}(2)` for `q = 2..5` to `2, 3, 3, 3`, and extended `verify_nonbinary_half_singleton.py` with zero-column enumeration, symbolic `Z[a]` checking (`check_Ga_symbolic`), and fail-closed CLI parsing.

## 1.0.0 (2026-12-31)

- Initial public version (`10.5281/zenodo.25835416`).
