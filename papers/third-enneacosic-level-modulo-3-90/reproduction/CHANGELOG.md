# Changelog

## 1.0.2 — 2026-12-24
- Replaced the verifier's `build_d(31)` self-comparison with the exact normalized difference `d_exact[k] = ((y[k] - gamma[k]) mod 3^90) / 27` computed independently from the Hensel square-root branch `y(sigma)^2 = 1 + sigma/2 + 54*Q(sigma)`.
- Added verifier checks for the quartic factorization system `(t^2 - P t + R)(t^2 + p0 t + r0)`, divisibility `27 | T_k`, `54*q_k == T_k mod 3^90`, `27 | (y_k - gamma_k)`, exact `v_3` distributions of truncation mismatches, prior-height layer counts (`Q_9^29 mod 9`, `Q_243^28 mod 243`), exact 8-term `Q_3(sigma)^30 mod 3` polynomial, `v_3(c_30) = 87`, and the `B_18` defect `2 * 3^89 mod 3^90`.
- Rejected unknown/invalid CLI arguments in the verifier with exit code `2` and documented the `999` sentinel in `EXPECTED_C[30..32]`.
- Added self-contained Section 1 definitions in `paper/main.tex`, clarified the scope of Zhao (2008) and Rosen (2013), tightened Abstract claims, corrected the Frobenius identity to `Q_3(sigma)^30 == Q_3(sigma^3)^10 (mod 3)`, included the explicit 8-term `Q_3(sigma)^30` polynomial, explained `T_90 = T_91 = 0`, cleaned PDF keywords, added `www.transoperability.org`, and formatted Open Questions into four parts.
- Made `paper/generate_fig.py` portable by removing hardcoded workspace paths and importing directly from `verification/`.

## 1.0.1 — 2026-12-22
- Following post-release review, clarified the truncation wording in the Abstract and Theorem 1 to match the verifier's `build_d(m_max)` checks exactly: `m <= 29` (omitting `m >= 30`) gives 0/120, `m <= 28` (omitting `m = 29`) gives 58/120, `m <= 27` (omitting `m = 28, 29`) gives 63/120, and `m <= 26` (omitting `m = 27, 28, 29`) gives 66/120.
- No verifier code or numerical results changed.

## 1.0.0 — 2026-12-21
- Initial exact release for the third enneacosic level modulo 3^90 (M_D = 3^87).
- Promoted block-shift engine from B_18 = 3^18 to B_19 = 3^19; confirmed v_3(B_19 S_1 - B_19^2 e_2) = 5*19 - 1 = 94 with unit 2 mod 3^95.
- Lifted Q_9(sigma)^29 mod 9 to Q_27(sigma)^29 mod 27: 24 of 32 prior interior gaps closed at v_3=2 plus new boundary k=118 (53/61 on [58,118], 8 gaps remaining).
- Confirmed Q_729(sigma)^28 mod 729 locked at 61/61 full closure on [56,116].
- Identified Q_3(sigma)^30 mod 3 skeleton: 8/58 entries on [60,117], split (8,0,0).
