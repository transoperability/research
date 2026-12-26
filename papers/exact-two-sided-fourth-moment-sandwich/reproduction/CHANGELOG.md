# Changelog

## 1.0.1 (22 December 2026)

- Post-release review: corrected Remark 1 endpoint description at $v = v_L$ to $b_3 = b = dL/(2L - d)$ (both laws degenerate identically to $\{-L, dL/(2L - d)\}$, reducing to $\{-L, L\}$ when $d = L$) and explicitly stated the upper endpoint $v = v_{\mathrm{hi}}$ ($b = a = 0$, $b_3 = M$, both laws equal $\{-L, 0, M\}$).
- Strengthened `verify_asym_sandwich.py` endpoint check from `4/4` width-only to `6/6` exact atom verification (adding `(d, L, M) = (1/2, 1, 2)` where $b_3 = b = 1/3$).
- Bumped version to `1.0.1` across manuscript and metadata (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`).

## 1.0.0 (21 December 2026)

- Initial public-format release.
- Proved exact two-sided quartic dual polynomial sandwich on `{-L} U [0, M]` with vanishing `y^3` coefficient.
- Documented the geometric ceiling-distance sum identity `b + a = 2(L+M)(v_hi - v)/D` and domain-exclusion remark.
- Added pure exact rational verifier (`verify_asym_sandwich.py`) and 300 DPI PNG Figure 1 (`raw/make_fig1.py`).
