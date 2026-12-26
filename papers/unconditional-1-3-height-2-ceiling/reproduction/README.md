# The Unconditional 1/3 Height-2 Ceiling, All-d Exact Integer Optimality via Midpoint-Augmented Sidon-Interval Hybrids, and Positive Non-Multiplicity Excess for All d >= 7

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Web:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.4 (December 2026)
- **Previous public version (1.0.3):** https://doi.org/10.5281/zenodo.25615304
- **Concept record:** https://doi.org/10.5281/zenodo.25472791
- **License:** CC-BY-4.0

## Summary of Main Results

1. **Unconditional Universal 1/3 Height-2 Ceiling (Theorem 2.1):** For every height-2 multiplicity Apéry set with $m > 2d$ whose Apéry drop $d \ge 2$ is attained at a $(2,2)$-dominant sum-center $C^* = 4m + \sigma$, with zero symmetry assumption on $R_2$, $|(R_1 + R_1) \cap R_2| \le (d^2 - d + 1)/3$ and $t(S) - e(S) \le (d^2 - d - 2)/3$ (and $t(S) - e(S) \le \lfloor (d^2 - 4d + 1)/3 \rfloor$ whenever $R_2 = M$ and $t(S) = |R_2|$).
2. **All-$d$ Exact Integer Optimality within the Matched-Set Class (Lemma 3.3 & Theorem 3.4):** Midpoint-augmented hybrids $\mathcal{H}^*_{h,q}(K)$ attain $t(S) - e(S) = \lfloor (d^2 - 4d + 1)/3 \rfloor$ at every $d = 3s \ge 6$ with exact runner-up gap $\Delta = 2q + 2$ (and even-core hybrids $\mathcal{H}^{\mathrm{even}}_{s+1,s-1}(K)$ attain the same ceiling with exact gap $\Delta = 2q + 1$, both proved across all centers), completing exact integer optimality within the Theorem 2.1(2) class for every $d \ge 4$.
3. **Positive Non-Multiplicity Excess for All $d \ge 7$ (Theorem 4.1 & Example 4.2):** The midpoint-only non-multiplicity family $\mathcal{H}^{*,\mathrm{nm}}_{h,0}(K)$ yields $d_m = 5 + h$, $t - e = h - 1$, and exact gap $\Delta = 1$ (proved across all centers), including an explicit hand-checkable $d = 7$ witness ($m = 22$, $\mu = 21$, $e = 15$, $t = 16$, $t - e = 1 > 0$). Sporadic examples in Section 6 realize $t > e$ for every $d \in \{3, 4, 5, 6\}$, while the proven super-linear threshold ($t - e > d - 2$) remains $d \ge 9$.
4. **All-$K$ Fixed-Drop Lifting (Corollary 4.4):** Incrementing $K = 0, 1, 2, \dots$ lifts $m, e, t$ by $+2(h+1)K \to \infty$ while keeping $d_m$, $t - e$, and $\Delta$ strictly invariant.

## Verification Replay

The standalone verifier `verify_univonethird.py` uses only the Python 3 standard library (`fractions`, `sys`), zero floating-point arithmetic, and zero `assert` statements:

```bash
python3 -I -S -B -W error verify_univonethird.py
python3 -O -I -S -B -W error verify_univonethird.py
python3 -I -S -B -W error verify_univonethird.py --full
python3 -I -S -B -W error verify_univonethird.py --negative   # exits with status 2
sha256sum -c SHA256SUMS.txt
```

## Package Contents (`univonethird_1.0.4/`)

- `univonethird_1.0.4.pdf` — compiled manuscript (A4)
- `main.tex` — LaTeX source
- `fig_univonethird.pdf` — two-panel vector figure
- `verify_univonethird.py` — standalone exact integer/rational verifier (Checks 1–7 + 4 negative traps)
- `CITATION.cff` — citation metadata (CFF 1.2.0)
- `CHANGELOG.md` — version history
- `LICENSE` — CC-BY-4.0 license
- `README.md` — this file
- `RUN_RECORD.md` — verification and build record
- `SHA256SUMS.txt` — SHA-256 manifest of all archived files

Concept DOI: https://doi.org/10.5281/zenodo.25472791

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650162
