# Changelog

## 1.0.0 (January 1, 2027)
- Post-release review repairs (5 items): (1) replaced raw theorem/lemma label strings with printed numbers of `arXiv:2612.48806v1`; (2) explicitly noted in Theorem 1 (and Open Questions 'Settled') that Algorithm 2 replaces $(k, T)$ with $(bk, bT)$ ($b = \lceil \log_2 |\Sigma| \rceil$); (3) added the explicit categorical consequence after the proof of Theorem 4; (4) corrected Theorem 3 proof part (3) for odd $b$ (positions $0, 2, \dots, b-1$); and (5) corrected Theorem 3 proof part (2) to iterate carry propagation from the lowest maximal run of ones.
- Moved the exact standard `Use of AI tools.` paragraph to the last unnumbered paragraph before References. Verifier scripts are unchanged from `1.0.0`.

## 1.0.0 — January 1, 2027
- Added verified arXiv, PMLR, and DOI identifiers to the three bibliography entries flagged in pre-flight: Bun–Steinke (2016, arXiv:1605.02065, doi:10.48550/arXiv.1605.02065), Cesar–Rogers (2021, PMLR 132, pp. 421–457, arXiv:2004.07223), and Dong–Durfee–Rogers (2020, PMLR 119, pp. 2597–2606, arXiv:1905.04273).
- Added `type: article` and updated `version: "1.0.0"` in `CITATION.cff`, updated `README.md`, removed stray `paper/missfont.log`, and refreshed `SHA256SUMS`. No mathematical theorem statements or verifier scripts changed.

## 1.0.0 — January 1, 2027
- Initial release candidate sharpening the privacy, surplus-sharpness, categorical invalid-codeword, and union-bound analyses of Babashah, Chaturvedi, Henzinger, and Steiner (arXiv:2612.48806v1) with zero change to Algorithm 1 or Algorithm 2.
- Removed internal labels from bundled verifier headers and final stdout markers (`ALL_CHECKS_PASS`); preserved identical mathematical logic across Python, ISO C99, and Lean 4.35.0.
