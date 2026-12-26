# Changelog

## 1.0.2 (2026-12-23)
- Fixed Concept DOI mismatch on page 1, `README.md`, and `RUN_RECORD.md`: `10.5281/zenodo.24898672` (bounded-support baseline) -> `10.5281/zenodo.25301368` (this paper's concept DOI).
- Added a full References section citing Shohat & Tamarkin (1943), Krein & Nudelman (1977), Schmudgen (2017), Gautschi (2004), and the bounded-support baseline record (`10.5281/zenodo.24898672`, v1.0.1 `10.5281/zenodo.24984496`).
- Strengthened Theorem 1 and Theorem 2 proofs with explicit weight positivity (`pi_2(m_1) = -V < 0` for `mu_G`; classical Radau positivity for `mu_L`), orthogonality rationale for `Delta_2 > 0`, and tilted-measure covariance rationale for `p_1 > 0`.
- Strengthened Theorem 4 proof with explicit existence of `mu_{GL,M}` and `mu_{R,M}` for large `M`, bounded-interval `O(1)` justification, tightness/uniform-integrability weak subsequential limit step promoting to full convergence for `n=4`, and the degenerate `V=0` singleton case.
- Added 4-part Open Questions and Acknowledgments; softened Abstract verification wording; preserved `verification/verify.py` byte-identical to v1.0.1; updated `CITATION.cff`.

## 1.0.1 (2026-12-23)
- Post-release review correction (Theorem 4 proof, `n=4` case) and pure-`Fraction` `binom()` hygiene.
- Added previous public version DOI (`10.5281/zenodo.25301369`).

## 1.0.0 (2026-12-16)
- Initial assumption-change manuscript replacing bounded support `[0, M]` with `[0, infinity)`.
