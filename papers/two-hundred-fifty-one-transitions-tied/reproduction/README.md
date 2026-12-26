# Two Hundred Fifty-One Transitions: Tied Reset Width 34, Pre-Jump Peak 179, Thirty-Three Drops, and Double Period-121 Return

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
Affiliation: B2AGI · TRANSOPERABILITY  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Version: 1.0.3  
Concept DOI: `10.5281/zenodo.25544420`  
Previous version (v1.0.2): `10.5281/zenodo.25571655` (earlier: v1.0.1 `10.5281/zenodo.25560221`, v1.0.0 `10.5281/zenodo.25544421`)

Version 1.0.3 addresses post-release review findings for v1.0.2 by restoring `https://www.transoperability.org/` to the Page 1 author block, correcting the Section 1 dyadic floor/ceil sign-enclosure derivation to match `verify_h172.py` verbatim (defining `lo` and `hi` via `q_j` and `q_j + 1`), aligning the `verify_h172.py` module docstring with the script's probe scope (algorithm code unchanged from v1.0.2), refining the Abstract shorter-tail slope statement (`o <= 208` vs `o >= 209`), clarifying the `m = 6, k = 2` boundary check in Theorem 1, adding a continuity note before Conjecture 4, removing non-subject tags from PDF keywords, and updating `CITATION.cff` and documentation.

## Contents

- `main.pdf` — 3-page A4 manuscript (compiled with `pdflatex`).
- `main.tex` — LaTeX source.
- `fig1_h172.png` — Two-panel summary figure (reset widths and exact tail slope minus `247/121`).
- `verify_h172.py` — Pure standard-library exact rational verifier (`fractions.Fraction`, `math.comb`, `sys`; zero floating-point arithmetic, zero `assert` statements, no file writes; algorithm body identical to v1.0.2, docstring updated in v1.0.3).
- `CHANGELOG.md` — Summary of changes in Version 1.0.3.
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Reproduction

Run the 4-way split verification in isolated dual mode (`python3 -I -B` and `python3 -I -B -O`):

```sh
python3 -I -B verify_h172.py --part 1
python3 -I -B verify_h172.py --part 2
python3 -I -B verify_h172.py --part 3
python3 -I -B verify_h172.py --part 4
```

Repeat with `-I -B -O` to confirm byte-identical output across modes. Note that full execution of all four parts takes roughly 10 minutes depending on CPU speed. In the v1.0.3 revision check, `--part 1` was re-executed in dual mode (`DIFF=0`) alongside an AST/diff confirmation that only the docstring of `verify_h172.py` changed relative to v1.0.2; parts 2--4 retain their prior v1.0.2 verification.

## Scope

Check 1 verifies positive outer brackets (`c_min - 1`, `c_max + 1`) and interior nonpositive probe points (`c_min`, midpoint, `c_max`) for the 251 recorded jump pairs `(m_j - 1, m_j)`. Check 2 verifies sampled next-gap clearance at `k + 1` (at the same three probe points) and probes `k = 2` at the start boundary `m = 6` (`c = 8..16` with `S <= 0` and outer `c = 7, 17` with `S > 0`). Window contiguity, endpoint maximality, `k`-maximality over all `c`, and intermediate non-jump orders `m_o < m < m_{o+1}` (separated as Conjecture 4) are not certified by `verify_h172.py`.

## Acknowledgments

The author thanks the authors of the works cited here, whose results this paper builds on.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25544420  
Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25571655

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25605860
