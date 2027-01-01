# Capacity Closure and Tightened Bounds for List-Decodable Algebraic Geometry Codes

Version: 1.0.8 (January 2, 2027)
Prior public versions: v1.0.7 (10.5281/zenodo.25871873), v1.0.6 (10.5281/zenodo.25870252), v1.0.5 (10.5281/zenodo.25860993), v1.0.3 (10.5281/zenodo.25858441), v1.0.2 (10.5281/zenodo.25850230), concept 10.5281/zenodo.25819485.
Author: Henry Chan Jung
B2AGI · TRANSOPERABILITY
ORCID 0009-0007-6512-3326
www.transoperability.com

## Contents
- `paper/main.pdf` — Compiled 7-page A4 manuscript (release candidate; no page-1 own-DOI banner).
- `paper/main.tex` — LaTeX source (reproducible with `SOURCE_DATE_EPOCH=1700000000 pdflatex`).
- `verify_xing_yuan_zhu_2612_40389_exact.py` — Pure-Python exact rational verifier (stdlib only, no floating point).
- `verify_xing_yuan_zhu_2612_40389_c99.c` — Float-free ISO C99 independent verifier matching Python stdout byte-for-byte.
- `xing_yuan_zhu_2612_40389_certificates.lean` — Bundled Lean 4 certificate file (verbatim; not re-compiled in this release).
- `CHANGELOG.md` — Release notes.
- `CITATION.cff` — Citation metadata (with concept and prior-version DOI identifiers; no top-level `doi:` on release candidate).
- `SHA256SUMS` — SHA-256 manifest for all archive files.

## Verification
From the top directory of this archive:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_xing_yuan_zhu_2612_40389_exact.py
python3 -I -B -O verify_xing_yuan_zhu_2612_40389_exact.py
python3 -I -B verify_xing_yuan_zhu_2612_40389_exact.py --negative 1
```

Each `--negative k` (`k = 1, 2, 3, 4`) tests a falsified mutant and exits with status 1. Invalid flags or values outside `{1, 2, 3, 4}` exit with status 2 and print usage to stderr.

To cross-check the C99 verifier:

```bash
gcc -std=c99 -O2 -Wall -Wextra -o verify_c99 verify_xing_yuan_zhu_2612_40389_c99.c
./verify_c99 | diff - <(python3 -I -B verify_xing_yuan_zhu_2612_40389_exact.py)
```

## Release candidate note

`1.0.8` addresses the post-release review of `1.0.7` (`10.5281/zenodo.25871873`): restores the `m | (rho - 1)` admissibility condition in Open Questions follow-up 2 (bounding the leading coefficient of `log log_p(q^m)` to `[24 log_2 r_inf / eps, 48 log_2 r_inf / eps]`), tightens the genus thresholds in Theorems 1B, 3, and 4 from `20`/`10` to `1885/108` and `1885/216`, and tightens CHECK_1 in both verifiers to enforce Theorem 1A's strict saving (`zc_l <= xyz_l - 1`). `SHA256SUMS` lists the exact bytes of all files in this archive.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876088

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 138006 bytes, SHA-256 43559b5a645d56165eca43bfd7aaa5b369eba2264fa283f3f074a418adc954e1. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
