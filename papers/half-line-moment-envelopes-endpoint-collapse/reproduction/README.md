# Half-Line Moment Envelopes and the Endpoint-Collapse Dichotomy (v1.0.2)

- **Version**: `1.0.2` (23 December 2026, post-release review of v1.0.1)
- **Concept DOI**: `10.5281/zenodo.25301368`
- **Previous public versions**: v1.0.1 (`10.5281/zenodo.25548282`), v1.0.0 (`10.5281/zenodo.25301369`)
- **Bounded-support baseline (separate record)**: Concept DOI `10.5281/zenodo.24898672`, v1.0.1 `10.5281/zenodo.24984496`
- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com/`, `https://www.transoperability.org/`)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript proving global survival and weight positivity of the 2-node Gaussian ($f^{(4)} \ge 0$) and 3-node Left Gauss–Radau ($f^{(5)} \ge 0$) lower envelopes on $[0, \infty)$, the fourth-moment deficit identity $m_4 - E_4 = H_2 / V$, and the endpoint-collapse dichotomy with escape scaling ($w_M M^3 \to V_L/m_1$, $w_M M^4 \to H_2/V$).
- `verification/verify.py`: Pure-rational (`fractions.Fraction`) verifier (unchanged from v1.0.1) checking `210` finite half-line distributions (`1,260` Gaussian lower checks, `1,050` Left Gauss–Radau lower checks, `171` $C_3$ asymptotic checks, `105` $C_4$ asymptotic checks, `39` / `105` degenerate pinned cases, and `1` arithmetic sanity check).

## Replay
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify.py
python3 -I -S -B -O -W error verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602196
