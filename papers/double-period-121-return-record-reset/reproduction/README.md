# Double Period-121 Return, Largest Certified Reset Width 27, Second-Largest Certified +19 Whiplash, Tenth Pre-Jump Drop, and Crossing Order 3500

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.5
Concept DOI: https://doi.org/10.5281/zenodo.25511506
Previous version (1.0.4): https://doi.org/10.5281/zenodo.25606164
Earlier version (1.0.3): https://doi.org/10.5281/zenodo.25572727
Earlier version (1.0.2): https://doi.org/10.5281/zenodo.25560834
Earlier version (1.0.1): https://doi.org/10.5281/zenodo.25544718
Earlier version (1.0.0): https://doi.org/10.5281/zenodo.25511507

## Contents

- `main.pdf`: 3-page A4 manuscript reporting `151` recorded jump transition pairs `o = 1..151` (`6 <= m <= 3568`, `151` completed plateaus and the opening of the `152`nd, crossing `m = 3500` at `o = 149`, `m = 3520`).
- `main.tex`: LaTeX source of `main.pdf`.
- `fig1_h162.png`: Two-panel figure (220 DPI) showing recorded reset widths `L_res(o)` and pre-jump widths `L_pre(o)` across `120 <= o <= 151` (preserved byte-identical from v1.0.0–v1.0.4 because no source plotting script is bundled; `"27 (max)"` denotes the largest certified reset width among `1 <= o <= 151`).
- `verify_h162.py`: Pure standard-library (`fractions.Fraction`, `math.comb`, `sys`) exact integer verifier with dyadic floor/ceil enclosures and recursive binary-splitting fallback. Zero floats, zero `assert` statements, zero file writes. Upgraded in v1.0.4–v1.0.5 to exhaustively scan every interior integer of all 151 reset windows in Check 1, enforce top-4 whiplash and `L_pre[141:151]` run gates in Check 5, and provide `--negative`, `--tail-only`, and strict CLI parsing (unknown flags exit `2`).
- `CITATION.cff`: Citation metadata (`version: "1.0.5"`, pending v1.0.5 placeholder `doi: "10.5281/zenodo.25617099"`, `type: article`, `license: "CC-BY-4.0"`).
- `CHANGELOG.md`: Summary of v1.0.5, v1.0.4, and v1.0.3 edits following post-release review.
- `SHA256SUMS`: SHA-256 checksums for all package files.

## Reproducibility

```sh
python3 -I -S -B verify_h162.py
python3 -I -B -O verify_h162.py
python3 -I -B verify_h162.py --negative
python3 -I -S -B verify_h162.py --tail-only
python3 -I -B -O verify_h162.py --tail-only
```

In this v1.0.5 revision check, `--tail-only` was executed in both `-I -S -B` and `-I -B -O` modes (byte-identical output, `SUMMARY: 3/3 checks PASSED (tail-only)`), `--negative` caught the mutated `o = 148` reset upper bound (`c = 7850`, `sign = +1`, exit `1`), and unknown CLI flags exit `2` with usage on stderr. Because Check 1 was upgraded in v1.0.4 to exhaustively scan all 2,927 interior integers of the 151 reset windows, the full Check 1–2 sweep is pending re-execution in this version (exceeds 19 minutes on typical single-core CPU).

## Verification Scope

`verify_h162.py` certifies outer positive brackets (`c_min - 1`, `c_max + 1`) for both windows, every interior integer (`c_min..c_max`) of all 151 reset windows, three interior nonpositive probe points (`c_min`, `c_max`, midpoint) of pre-jump windows, sampled next-gap clearance at `k + 1`, and exhaustive interior signs at the start boundary `m = 6`. Global maximality of `k` over all `c`, untested interior integers of pre-jump windows, and intermediate non-jump orders (`m_o < m < m_{o+1}`) are not exhaustively scanned by the script and remain open (Conjecture 4).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617099
