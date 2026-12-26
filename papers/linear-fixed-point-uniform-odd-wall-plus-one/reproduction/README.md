# A Uniform Analytic Proof of the Odd-Redundancy Wall + 1 Theorem

- **Author**: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID**: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)
- **Websites**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: 1.0.1 (2026-12-17)
- **DOI**: DOI pending archival assignment
- **Previous version**: https://doi.org/10.5281/zenodo.25311136

## Main Result

For every integer $m \ge 4$ (every odd redundancy $r = 2m + 1 \ge 9$), no binary linear $[n, n - (2m + 1), d]$ code with minimum distance $d \ge 3$ and $A_3(C) \ge n$ exists for any $n \ge 2^m + 1$:

$$n_0(2m + 1) \le 2^m + 1 = n_{\mathrm{wall}}(2m + 1) + 1 \qquad (\forall\, m \ge 4).$$

For all $m \ge 7$ ($r \ge 15$), the proof is elementary, closed-form, and computer-free across all three regimes of the depth-$10$ third-moment sieve for all $n \ge 2^m + 1$ and all $t \ge n$, combining:
1. **Case 1:** Cubic two-point tangent envelopes ($B = t - 11$, $q_S = 3$, $q_{S^c} = \lfloor t/2 \rfloor$) yielding $12$ strictly positive shifted-variable coefficient polynomials in $x = n - 129 \ge 0$.
2. **Case 2:** Exact subspace-rigidity identity with square completion $(c - 2s)^2 / c \ge 0$ for $z_{\mathrm{tot}} \ge M - 1$ and $5y^2 + 1082y + 57192 > 0$ ($y = M - 128 \ge 0$) for $z_{\mathrm{tot}} \le M/2 - 1$.
3. **Case 3:** Strength-$3$ MacWilliams universal identity $2\,\mathrm{gap}_2 = -\delta(t - \delta)(2^{r-1} - 2t + 2\delta)$, cancelling both $\delta$ and $L = \mathrm{lcm}(1, \dots, \delta)$ in the $O(1)$ Universal Weighted Cauchy-Schwarz Pre-Certificate with zero relation-code enumeration.

## Archive Contents

- `paper/main.pdf` — Compiled manuscript (7 pages, A4)
- `paper/main.tex` — Complete LaTeX source
- `verification/verify_uniform_odd_wall_plus_one.py` — Standalone pure-integer, zero-division, zero-float, zero-assert, zero-I/O verifier
- `RUN_RECORD.md` — Build and dual-mode verification record
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `SHA256SUMS` — Release metadata, citation, license, and SHA-256 checksums

## Verification

```bash
python3 -I -B verification/verify_uniform_odd_wall_plus_one.py
python3 -I -B -O verification/verify_uniform_odd_wall_plus_one.py
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25398136
