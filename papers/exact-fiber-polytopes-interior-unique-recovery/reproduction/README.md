# Exact Fiber Polytopes, Interior Unique Recovery, and Central $q$-Nomial Collisions for $q$-ary Cyclic Moving Sums

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.0` (December 2026)  
**Placeholder DOI:** `10.5281/zenodo.25615180`  
**License:** `CC-BY-4.0`

## Overview

This package contains the manuscript, standalone exact-rational verification script, figure-generation script, citation metadata, and execution record for *Exact Fiber Polytopes, Interior Unique Recovery, and Central $q$-Nomial Collisions for $q$-ary Cyclic Moving Sums*.

For any finite alphabet $\{0, 1, \dots, q-1\}^N$ ($q \ge 2$) and cyclic moving-sum operator $H_{N,W}$ with $d = \gcd(N, W)$ and $m = N/d$, the paper proves the exact lattice-slice fiber generating function $[t^T]\prod_r(1+t+\dots+t^{s_r})$, the exact image cardinality $(q^m-(q-1)^m)^{d-1}(q^m+(d-1)(q-1)^m)$, the exact unique-recovery count $2(q^m-(q-1)^m)^d - B_q(m)^d + d(q-2)^m B_q(m)^{d-1}$ (isolating interior uniquely recoverable signals for $q \ge 3$), the central $q$-nomial maximum collision class $M_q(N,W)$, and exact $d=2$, $d=3$, and $q \to \infty$ scaling laws.

## Package Contents

- `qary_cyclic_sum_1.0.0.pdf` — Compiled manuscript (0 LaTeX warnings, 0 overfull/underfull boxes).
- `main.tex` — Complete LaTeX source for the manuscript.
- `fig_qary_sum.pdf` — Two-panel vector figure ($d=2$ decay law and central $q$-nomial growth).
- `verify_qary_cyclic_sum.py` — Standalone exact-rational verifier (`collections`, `fractions`, `itertools`, `math`, `sys` only; zero floating-point arithmetic, zero `assert`, read-and-print only).
- `raw/make_fig_qary_sum.py` — Reproducible matplotlib script that generates `fig_qary_sum.pdf` (not invoked by the verifier).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Exact verification commands, stdout digest, and build summary.
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged files.

## Reproducing the Exact Verification

```bash
python3 -I -B verify_qary_cyclic_sum.py > out_std.txt
python3 -I -B -O verify_qary_cyclic_sum.py > out_opt.txt
diff -u out_std.txt out_opt.txt
```

Both commands exit with status `0`, empty stderr, and byte-identical stdout (SHA-256 `e0b86243b3cb3aa6525387d17a56ea4122212de5193cbc84d5a0a7f24cf393fd`).

Run the adversarial negative-control suite (exits with status `2`):

```bash
python3 -I -B verify_qary_cyclic_sum.py --negative
```

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615180
