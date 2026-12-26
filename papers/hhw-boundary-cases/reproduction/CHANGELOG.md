# Changelog

## 1.0.3 — 2026-12-16
- Added inclusion-exclusion and Pascal's identity derivation ($N_j = \binom{n}{r} - 2\binom{n-3}{r} + \binom{n-6+j}{r}$, difference $\binom{n-6}{r-1}$) and direct-enumeration values for $(20,6)$ and $(23,7)$ in `paper/main.tex`, explicitly noting that this count comparison does not replace a separate lower-bound certificate.
- Documented the preservation scope of the twelve external $d=8$ certificate streams (`doi:10.5281/zenodo.24582508`, pinned in `hhw8/DEPENDENCIES.json`).
- Replaced CLI-mode `verify.py` with a zero-argument, read-only, `subprocess`-free pure-Python verifier (`python3 -I -B verify.py` and `python3 -I -B -O verify.py` produce identical output without `-O` skips).
- Converted `premises/verify_small_bases.cpp`, `hhw7/consume_dag_v02.cpp`, `hhw8/stream_check_v02.cpp`, and `hhw8/stream_check_v04.cpp` to deterministic standalone C++17 `main` entry points (`-O0` and `-O3` produce identical stdout with no CLI arguments).
- Aligned `CITATION.cff` (`version: "1.0.3"`, `date-released: "2026-12-16"`), `paper/main.tex` metadata, websites, keywords, and the DOI line under the title.
- Added an "Open questions" section to the paper.
- Repaired six scripts in `hhw8/`: `consume_v03.py` and `archived_consume_v03.py` now look up streams by file name; `validate_table_v01.py` recognises the rejection of its five altered tables and no longer writes a file; `audit_external_leaves_v03.py` says that it was not run when the external streams are absent; `consume_quotient_v02.py` and `audit_root_return_v01.py` recognise the rejection of their altered inputs and no longer write a file. Checks written as `assert` are now explicit, so they also run under `python3 -O`. The mathematics and the certificates are unchanged.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-11-29
- Clarifies the verification and replay documentation.

## 1.0.0 — 2026-11-27
- First public release.
