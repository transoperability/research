# Changelog

## 1.0.6 — 2026-12-24
- Post-release review repairs (all theorems, propositions, formulas, numbers, Lean files, C programs, and witness outputs unchanged from `1.0.5`):
  - Consolidated checksums into the single root `SHA256SUMS` manifest (`21/21` active files, including `witnesses/HISTORICAL_RELEASES.md` and `witnesses/zhu_exact_out.txt`), removing the redundant `witnesses/SHA256SUMS` and its replay command from `README.md`, `RUN_RECORD.md`, and `paper/main.tex` Appendix A so the archive contains exactly one `SHA256SUMS`.
  - Corrected F. Zhu citation section and version across `paper/main.tex` (Abstract, Section 1, Acknowledgements, Appendix A, bibliography): `Question 1, Section 4` / `Section 4` -> `Open Question 1 (Section 5)` / `Section 5`, and `arXiv:2511.01071v3, 2026` -> `arXiv:2511.01071v2, 2025`.
  - Unified version labels to `1.0.6` (`24 December 2026`) across folder name `informatica-nq-zhu-1.0.6`, `paper/main.tex`, `README.md`, `RUN_RECORD.md`, and `CITATION.cff`, and clarified the Zenodo concept record line on page 1.
  - Updated `verification/verify_zhu_census.py` and `verification/verify_nq_zhu_v3.py` summary tokens to match the paper's exact scope: witness check `(maximality by C census)` and `arithmetic identities ...; general formulas remain conjectures (paper, Appendix A)`.
  - Updated Section 1, third paragraph to include all five exact length-nine ternary values (`15, 47, 55, 61, 57`) alongside the Abstract and Proposition 3.

## 1.0.5 — 2026-12-23
- Released as 1.0.5: version 1.0.4 was already published (10.5281/zenodo.25548239); this is candidate 1.0.4-rc2 under the next version number.
- Post-release review correction (all theorems, propositions, formulas, numbers, Lean files, C programs, Python verifiers, and witness outputs unchanged from `1.0.3`):
  - Fixed Appendix A (`paper/main.tex`, *Cyclic construction and proposed general maxima*) for the \(a=0\) class: replaced the false sentence asserting that \(2c\) is a suffix of the other two suffixes with the accurate statement that \(2c\) is a subsequence of both \(12c\) and \(21c\) (deleting the \(1\) from either leaves \(2c\)).
  - Qualified Section 1, second paragraph (`paper/main.tex`): changed "therefore falls short" to "can therefore fall short" (at \(t=1,2\), the binary substitution equals the census maxima \(1\) and \(n\)).
  - Retitled `certificates/zhu_nq_proof.md` from `Proof Certificate — NQ_ZHU` to `Proposed proof (combinatorial reductions not independently checked; see paper, Appendix A)`.

## 1.0.3 — 2026-12-16
- Verification replay hygiene repair (mathematics and `witnesses/zhu_exact_out.txt` unchanged): removed `subprocess` and `TemporaryDirectory` from `verification/verify_zhu_census.py` so the Python script runs strictly read-only (verifying the 9 recorded maxima in `witnesses/zhu_exact_out.txt` plus independent pure-Python replay of the `(4, 1, 3, 8, 4)` witness `N = 44`), while `verification/zhu_exact_explorer.c` and `verification/zhu_census_q4_n8.c` remain standalone C11 programs with `main()` for independent `-O0`/`-O3` compilation and replay.

## 1.0.3 (packaging draft 4) — 2026-12-16
- Packaging and manifest repair (mathematics, certificates, and verifiers unchanged from `1.0.3 (packaging draft 3)`): included `witnesses/SHA256SUMS` in the root `SHA256SUMS` manifest (22/22 files, excluding root `SHA256SUMS` itself) while keeping `witnesses/SHA256SUMS` valid within `witnesses/` (2/2 files).
- Replaced stale `witnesses/SHA256SUMS_v2` and `witnesses/SHA256SUMS_v3` listings in `README.md` and `paper/main.tex` Appendix A with `witnesses/HISTORICAL_RELEASES.md`, and explicitly distinguished archival provenance digests in `witnesses/HISTORICAL_RELEASES.md` from active verification commands.

## 1.0.3 (packaging draft 3) — 2026-12-14
- Added Proposition 3 (`prop:nine_ext`) and pure-Python exhaustive verifier `verification/verify_zhu_n9_exact_ext.py`, establishing exact ternary length-nine maxima `N_3(9,1,3,4)=61`, `N_3(9,1,4,4)=57`, `N_3(9,2,3,3)=15`, and `N_3(9,2,3,5)=55` with explicit witnesses, and documented the alphabet-normalization symmetry reduction and lossless subset-monotonicity pruning in the proof.
- Standardized check labels across `verification/verify_nq_zhu.py`, `verification/verify_nq_zhu_v2.py`, `verification/verify_nq_zhu_v3.py`, `verification/zhu_exact_explorer.c`, and `witnesses/zhu_exact_out.txt` to neutral reader-facing terminology (`Binary baseline`, `Boundary check`), removed wall-clock timing output from the Python verifiers for strict byte-identical `-I -B` vs `-I -B -O` output, and replaced remaining division/path operators so all six Python scripts have integer-only ASTs (`floats=0 asserts=0 divs=0 eval_exec=0`).
- Reorganized `witnesses/SHA256SUMS` to use paths local to `witnesses/` (`HISTORICAL_RELEASES.md`, `zhu_exact_out.txt`), preserving earlier release manifests in `witnesses/HISTORICAL_RELEASES.md`.
- Updated `paper/main.tex` metadata, homepages, `Keywords` line, `hidelinks` hyperref configuration, and `url` package configuration (`pdflatex` clean compile, 0 errors, 0 overfulls).

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
