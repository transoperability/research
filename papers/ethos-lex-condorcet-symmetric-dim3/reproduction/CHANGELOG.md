# Changelog

## 1.0.2 — 2026-12-13
- Separated the three-seat sharp opposition bound (`3/8`, Theorem 2 / Example 1, which has Condorcet dimension 2) from the two-seat sufficiency problem under `2 x Z_4` on eight candidates.
- Added Theorem 3, Example 2, and Table 2 settling the two-seat question for `2 x Z_4`: proved directly without computer assistance that every `2 x Z_4`-invariant distribution satisfies `min(rho_p({0,1}), rho_p({4,6})) <= 1/2`, and exhibited an eight-ballot `2 x Z_4`-invariant election in which all 28 pairs have opposition exactly `4/8 = 1/2` (so no pair is `1/2`-undominated, two seats do not suffice, the sharp worst-case pair opposition is `1/2`, and the worst-case Condorcet dimension under `2 x Z_4` is exactly 3).
- Added standalone stdlib-only exact-integer verifier `verification/verify_two_seat_fourcycles.py` (zero floats, zero asserts, zero true division, zero dynamic evaluation) with dual-mode (`-I -B` and `-I -B -O`) verification.
- Updated metadata (affiliation, ORCID, institutional URLs, visible and PDF keywords) while preserving all baseline `1.0.1` certificates, verifiers, and witness files unchanged.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
