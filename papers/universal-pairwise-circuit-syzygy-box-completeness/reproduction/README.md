# Universal Pairwise-Circuit Syzygy-Box Completeness, O(s) Bipartite Conformal Circuit Rounding, and Full Palindromic Set Equality for Arbitrary Numerical Semigroups

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.1 (`doi:10.5281/zenodo.25492742`, Previous version: `doi:10.5281/zenodo.25453068`, License: CC-BY-4.0)

## Changes from Version 1.0.0

- Added a self-contained proof in Section 5.1 that the canonical midpoint slice $\mathcal{L}_{V_{\mathrm{univ}}}(a, N_{\mathrm{mid}})$ has full affine rank $s$ for every primitive tuple with $s \ge 3$, and separated the $s = 2$ case where the slice is a singleton of rank $1$.
- Tightened boundary formulations in Lemma 3.2 (the $z = 0$ case), Corollary 4.2(b) (explicit $\Delta_i(a) \ge 2$ condition), Corollary 5.1 (degenerate $\Sigma_U = \Sigma_1$ case), and the Figure 1(b) caption.
- Added standard Acknowledgments and AI Disclosure sections.

## Contents

- `circuitbox_frob_1.0.1.pdf` — Compiled paper PDF.
- `main.tex` — Complete LaTeX source.
- `fig_circuitbox_frob.pdf` — Publication 2-panel vector figure illustrating $O(s)$ conformal circuit rounding on non-$M$-matrix $a=(6,7,9,10)$ and step-count scaling $r \le s-1$ across $s = 2 \dots 6$ (unchanged from Version 1.0.0).
- `verify_circuitbox_frob.py` — Standalone exact rational verifier (`fractions`, `sys` only; zero floats; zero `assert` statements; unchanged from Version 1.0.0).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS.txt` — SHA-256 checksums for all release files.

## Reproducing the Exact Rational Verification

Run the standalone verifier under standard and optimized isolated Python 3 modes, plus the negative control:

```bash
python3 -I -S -B verify_circuitbox_frob.py
python3 -I -S -B -O verify_circuitbox_frob.py
python3 -I -S -B verify_circuitbox_frob.py --negative   # expected exit code 2
```

All five suites execute in exact integer and `fractions.Fraction` arithmetic:
1. **Suite 1:** Non-$M$-matrix $c_{\min}$ counterexamples ($a=(6,7,8,9)$ hole $[48]$; $a=(6,7,9,10)$ holes $[50,59]$) and exact $\Delta(a)$ slack identity across $s=2 \dots 6$.
2. **Suite 2:** Full palindromic set equality and constructive $O(s)$ bipartite conformal circuit rounding certifying 6,950 witnesses across $s=2 \dots 6$ (symmetric $V = 2\Delta - \mathbf{1}$ and asymmetric pinned boxes), all in $r \le s - 1$ steps.
3. **Suite 3:** Sub-threshold proximity band certification (348 exact lower and mirror witnesses).
4. **Suite 4:** Full-rank affine Lorentz cut-cone witness lifts for $s=4, 5, 6$ non-$M$-matrix profiles.
5. **Suite 5:** Sub-threshold extinction at $V = c_{\min}$ (rank 0) and full-rank revival (rank 4) at $V = 2\Delta - \mathbf{1}$.

## PDF Build Record

- **File:** `circuitbox_frob_1.0.1.pdf`
- **Build command:** `pdflatex main.tex` (3 passes, 0 warnings, 0 overfull/underfull boxes)
- **Producer:** `pdfTeX-1.40.24`
- **CreationDate:** `Mon Dec 21 13:54:59 2026 UTC`
- **Pages:** 9
- **Size:** 419335 bytes
- **SHA-256:** `ef15c267f8da1597c6d2101c07779e49175092d176287d9c6635cef49a26462f`

Previous version archive: https://doi.org/10.5281/zenodo.25453068

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25492742
