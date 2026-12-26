# Run record, version 1.0.4

- Main script (`verify_unconditional_hexagonal_zonotope_discrete_bm_addendum.py`, byte-identical to 1.0.3): `python3 -I -B` and `python3 -I -B -O` byte-identical, `exit 0`, `66226 / 66226` checks pass; output SHA-256 `042527f62569b3441df50de64eb4c24e400796ee1c40663bd5219d8f420f2853`; negative controls `--negative 1|2|3` all exit `1` (3/3 caught); unknown flag `--bogus` exits `1`.
- `check_generators.py` (byte-identical to 1.0.3): `python3 -I -B` and `python3 -I -B -O` byte-identical, `exit 0`, output SHA-256 `0bda547ef6e6836ffaf7441ed3dbfccc9990af3b4f5ccac4c944f8db7254e3dc`, `PASS`. Counts `(8,6,8)` and `(27,12,40)`; `part (a): 11008 pairs`; `4` equality sets on the `4x4` grid, all translates of `H(1,1,1)`.
- Lean 4 (`UnconditionalHexagonalZonotopeDiscreteBMAddendum.lean`): preserved byte-identical from `1.0.2` and `1.0.3` (`lean` compiler not installed in this build environment, so not re-executed here).
- Revision trigger: post-release review (novelty scope for same-parity subfamily and parallelogram cases, Conjecture 5 numbering, title-page `.org` URL alignment, `vHKT2023` journal citation, minor exposition clarifications, and PDF keywords cleanup).
- PDF (`Jung_2026_hexagonal-zonotope-discrete-bm_1.0.4.pdf`): 8 pages (A4), compiled via 2-pass `pdflatex` with zero errors, zero warnings, zero overfull boxes.
- Concept DOI: `10.5281/zenodo.25452978`
- Previous version (v1.0.3): `doi:10.5281/zenodo.25602474`

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25615803
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
