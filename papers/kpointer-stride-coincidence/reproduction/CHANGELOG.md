# Changelog

## 1.0.2

Corrections following post-release review of 1.0.1 (`doi:10.5281/zenodo.25547726`):

- Narrowed verification-scope claims in the Abstract and Appendix A to match what `verification/verify_kpointer_stride.py` checks (coincidence schedule on `n <= 4` systems with 3-pointer shifts, synthetic `mu = 4` witness, `(1,3,4)` inverse-recovery formula, non-coprime shortcut, bounded `lambda in {1,2}, a_3 < 9, mu = 0` CRT check plus the `lambda = 3` witness; cost optimality and general-`k` claims rest on the analytic proofs). Renamed `empty-schedule controls` to `empty schedules`.
- Updated `verification/verify_kpointer_stride.py` to include two built-in negative controls (`negative_control=2`), trigger exit code 2 under `--negative`, and reject unknown CLI arguments with exit code 2; updated `README.md` Replay commands to include `-O` and `--negative`.
- Added Concept DOI `10.5281/zenodo.25288972` to the manuscript header, `README.md`, and `CITATION.cff`; moved topic keywords before affiliation keywords in `main.tex` and `CITATION.cff`; added `https://www.transoperability.org/` to the Page 1 author block and `license: "CC-BY-4.0"` to `CITATION.cff`.
- Added the one-line derivation of `j_0 = lambda * ceil(m/a)` in Theorem 2(2), narrowed the `lambda = 2` obstruction wording to "matching infinitely often", stated `mu = 0` explicitly for the `lambda = 3` witness, clarified Theorem 2(1) spacings as post-transient periodic match spacings, clarified `k >= 3` vs `k >= 2` scope in Theorem 2, added a standard Chinese Remainder Theorem reference, and added an Open Questions section.
- Standardized the `Use of AI tools.` disclosure sentence verbatim.

## 1.0.1

Corrections following post-release review of 1.0.0 (`doi:10.5281/zenodo.25288973`):

- Corrected Theorem 2(2) and its proof (p. 2): with `m = max{1, ceil(mu/lambda)}`, `C_k` among tuples with `gcd(lambda, a_2 - a_1, ..., a_k - a_1) = 1` is uniquely minimized by `(m, m+1, ..., m+k-1)` with value `lambda * k * (2m + k - 1) / 2`. In particular, `(1, 2, ..., k)` is optimal if and only if `mu <= lambda`.
- Corrected the first sentence of the Abstract: in the two-pointer baseline, one run recovers an unknown cycle length `lambda` when `b - a = 1`, while for larger stride differences two runs with coprime differences suffice.
- Added `type: article` to `CITATION.cff`, labeled the previous published version DOI explicitly, and removed pre-release tags from package filenames and metadata.
- Unchanged: `verification/verify_kpointer_stride.py` is byte-identical to 1.0.0.
