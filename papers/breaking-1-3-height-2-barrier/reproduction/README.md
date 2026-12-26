# Exact All-Height Quadratic Asymptotic Constant 1/2 via Height-4 Sidon-Reflection Apery Sets

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`)  
**ORCID:** `0009-0007-6512-3326`  
**Version:** `1.0.4` | **DOI:** `doi:10.5281/zenodo.25570923` | **Previous version:** `doi:10.5281/zenodo.25557636` (v1.0.3; concept: `doi:10.5281/zenodo.25472165`) | **License:** CC-BY-4.0  
**Manuscript:** `exacthalf_1.0.4.pdf` (16 pages, A4, pdfTeX, 0 warnings, 0 overfull boxes, 532844 bytes)

## Overview

This repository package contains the manuscript, LaTeX source, vector figure, and standalone exact rational/integer verification script proving that height-4 Sidon-reflection Apery sets surpass the unconditional height-2 barrier (1/3) and establish the exact universal all-height quadratic constant 1/2 across all four extremal type-dimension excess functions:

- **Reflection-Duality Cancellation (Lemma 2.1):** Under `C* = 6m + sigma` (`3*sigma < m`, `m + sigma` odd), all background matched residues in `(0, sigma)` and `(sigma, m)` cancel identically between minimal generators and pseudo-Frobenius elements.
- **Multiplicity Height-4 Family (Theorem 3.2):** Achieves `t(S) - e(S) = floor((d^2 - 6d + 6) / 2)` for every integer `d >= 7` and `K >= 0`, strictly dominating the height-2 ceiling `floor((d^2 - 4d + 1) / 3)` for every `d >= 9` (first breaks: `16 > 15` at `d = 9`, `23 > 20` at `d = 10`), with all-`K` fixed-drop invariance of `d` and `t - e` and exact `+2` lifting on explicit cluster-separation windows.
- **Even and Odd Non-Multiplicity Height-4 Families (Theorems 4.3 and 4.5):** Scale-5 non-multiplicity families with `mu(S) = m - 1 < m` (`m in MinGen(S)`) achieving `t(S) - e(S) = 2q^2 - 1 = (d^2 - 12d + 34) / 2` for even `d = 2q + 6 >= 12` (strictly beating the height-2 ceiling for all even `d >= 24`) and `t(S) - e(S) = 2q^2 + 2q - 1 = (d^2 - 12d + 33) / 2` for odd `d = 2q + 7 >= 11` (strictly beating the height-2 ceiling for all odd `d >= 25`), with unique `C* = 6m + sigma` and all-`K` fixed-drop lifting.
- **Exact Universal Limit 1/2 (Corollary 4.6):** Squeezes all four normalized extremal functions (`non-mult mingen`, `non-mult`, `mingen`, and unrestricted `T_max(d)/d^2`) to the exact limit `1/2`.

## Changes from Version 1.0.3

Following post-release review, Version 1.0.4 adds the complete unique-center `C* = 6m + sigma` exclusion proof to Theorem 4.3 (handling `H(m - 1) = 0` at both `k = 6, c != sigma` and `k != 6`), expands all Kunz closure cases and the `x' - x != L` separation argument for `sigma - X + 1` decomposability, justifies the `-12` initial lifting window shift, promotes the odd-`d` non-multiplicity construction into full Definition 4.4 and Theorem 4.5 (`d = 2q + 7 >= 11`), adds verified odd-`d` rows to Table 2 and `build_h4_nm_odd` plus non-multiplicity uniqueness checks to `verify_exacthalf.py`, adds verified Zenodo concept DOIs to the cited series works, corrects the concept DOI to `doi:10.5281/zenodo.25472165`, tightens the title and Abstract, and updates Version 1.0.4 metadata and checksums.

## Verification

Run the standalone zero-floating-point Python verifier (standard library only, `fractions.Fraction` and `sys`):

```bash
python3 -I -S -B -W error verify_exacthalf.py
python3 -I -S -B -O -W error verify_exacthalf.py
python3 -I -S -B -W error verify_exacthalf.py --full
python3 -I -S -B -W error verify_exacthalf.py --negative   # exits with code 2 (4/4 traps caught)
```

Verify file integrity:

```bash
sha256sum -c SHA256SUMS.txt
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25570923
