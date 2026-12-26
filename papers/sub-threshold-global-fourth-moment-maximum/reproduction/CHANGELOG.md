# Changelog

## 1.0.0 (21 December 2026)

- Initial public-format release.
- Proved the sub-threshold global unpinned fourth-moment maximum on `[-L, M]` (`d^2 <= v <= v_R`) using the single even quartic dual polynomial `S_int(x) = (|x| - a)^2 (|x| - M)(|x| + 2a + M) <= 0`.
- Established the closed-form complete global envelope across all `v in [d^2, v_hi]` and proved the exact concave kink jump at `v = v_R`.
- Added pure exact rational verifier (`verify_complete_envelope.py`) and 300 DPI PNG Figure 1 (`raw/make_fig1.py`).
