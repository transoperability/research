# unif-robust-junta-swap-1.0.1

A short corollary note connecting the non-adaptive lower bound of Chen, Liu, Servedio, Sheng, and Xie (`arXiv:1802.04859`, Theorem 1.2 and Lemma 5.1) to Problem 1.17 and Problem 1.13 of Chen, Ferreira Pinto Jr., Harms, and Servedio (`arXiv:2611.27033v1`, ITCS 2027) via a direct random-subset-to-uniform distribution-swap step.

Web: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `paper/main.tex` — LaTeX source of the manuscript (`1.0.1`).
- `paper/main.pdf` — compiled manuscript PDF (`1.0.1`).
- `verify_robust_junta.py` / `verify_robust_junta.c` / `verify_robust_junta.out` — Finite arithmetic and toy-cube checks (60/60, `FNV1A_64: bde3449029656800`, `STATUS: PASS_ALL`; C99 compiles cleanly with `-Wall -Wextra -Werror`).
- `check_independent_robust_junta.py` / `check_independent_robust_junta.out` — Independent exact rational checker (7/7 + `C4b_ETA_FAILS_AT_K19`, `STATUS: ALL_OK`).
- `RobustJuntaLB.lean` / `RobustJuntaLB.axioms.out` — Core Lean 4 arithmetic lemmas (16 theorems, no imports) and pre-recorded axiom report. `lean` is not installed in the build host used for this release, so the Lean file is carried forward without re-execution.
- `CHANGELOG.md` — Release notes.
- `RUN_RECORD.md` — Replay commands and outputs recorded during packaging.
- `SHA256SUMS` — SHA-256 checksums for all files in this archive.

## Replay

```bash
python3 -I -B verify_robust_junta.py
python3 -I -B -O verify_robust_junta.py
gcc -O2 -std=c99 -Wall -Wextra -Werror -o /tmp/verify_rj verify_robust_junta.c && /tmp/verify_rj
python3 -I -B check_independent_robust_junta.py
python3 -I -B -O check_independent_robust_junta.py
```

## Notes on Scope

The verification scripts check arithmetic inequalities and small-cube identities only. Yao's minimax principle, the coupling argument, and the union bound are proved by hand in the manuscript. Appendix A records arithmetic ingredients for an alternative construction without proving farness or view closeness. See Section 3 of the paper for full details on Suite 6's oracle choice, negative mode 3 hash behavior, Suite 3's cell count (`L = 2^k = 4`), and Lean 4 scope (`thm03–05`, `thm11`, `thm14`, and `thm15` at `k = 20`).

## Status

Version 1.0.1 (2026-12-25) — Preprint (version DOI pending assignment).
Concept DOI: https://doi.org/10.5281/zenodo.25615689 · Prior v1.0.0: https://doi.org/10.5281/zenodo.25615690

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619655
