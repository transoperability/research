# Run Record

Date: December 24, 2026

## Build and Verification Environment

- Python: `python3` (standard library `sys` only for `verify_alon_moran_2608_21579.py`)
- C compiler: `gcc -std=c99 -O2 -Wall -Wextra` with `__int128` extension
- TeX engine: `pdflatex` (2 passes, 0 errors, 0 warnings, 0 overfull hboxes, 8 pages A4, 411,201 bytes [candidate build, superseded by released 9-page PDF])
- Lean 4: not installed in this environment; `lean/alon_moran_2608_21579_phase_transition.lean` preserved verbatim (integer arithmetic only; Theorems 10, 13, 14 are trivial identities)

## Executed Checks

1. `python3 code/verify_alon_moran_2608_21579.py`
   - Result: `TOTAL=123 FNV1A_64=3b3468130b8053a1` (exit 0)
   - Suites: 38 + 35 + 28 + 6 + 9 + 7 = 123 checks
   - Negative controls `--negative 1`, `--negative 2`, `--negative 3`: all exited with code 1.

2. `gcc -std=c99 -O2 -Wall -Wextra -o verify_c code/verify_alon_moran_2608_21579.c && ./verify_c`
   - Result: `TOTAL=123 FNV1A_64=3b3468130b8053a1` (exit 0, bit-identical to Python)
   - Negative controls `--negative 1`, `--negative 2`, `--negative 3`: all exited with code 1.

3. `python3 code/check_independent_conditional_noise.py`
   - Result: `CHECKS=52491 FAILS=0` (exit 0)
   - `E2 min m*D/(p^2 n) = 0.0968`
   - `H n=4 p=0.30 mean_Q=3.407 bound=22.776`
   - `H n=4 p=0.45 mean_Q=7.703 bound=358.753`
   - `H n=3 p=0.20 mean_Q=4.163 bound=42.009`
   - `H n=5 p=0.25 mean_Q=8.940 bound=208.178`
   - Mutations `--mutate 1` (725 fails), `--mutate 2` (2915 fails), `--mutate 3` (6 fails): all exited with code 1.

4. `paper/main.tex` -> `paper/main.pdf`
   - Two-pass `pdflatex`: exit 0, 8 pages, 411,201 bytes [candidate build, superseded by released 9-page PDF], 0 warnings, 0 errors, 0 overfull hboxes.

## 1.0.1 delta (2026-12-24)
- Applied all post-release review fixes to `paper/main.tex` (scripts and Lean 4 file unchanged from 1.0.0).
- Recompiled `paper/main.pdf`, verified zero leaks, refreshed `SHA256SUMS`, and rebuilt ZIP outside the package folder.

## 1.0.2 delta (2026-12-25)
- Applied all 4 required and 3 recommended post-release review fixes to `paper/main.tex`, `CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, and `CITATION.cff` (verification scripts and Lean 4 file unchanged from 1.0.0).
- Recompiled `paper/main.pdf` (2-pass `pdflatex`, 0 errors, 0 warnings, 0 overfull hboxes, 9 pages A4, 461,562 bytes candidate; deposited file re-typeset with Tectonic, 140,996 bytes, SHA-256 `6c1b0bf3ab59ec8995f20d84c9259b32fd68991b40941fd0c96978121931f8d4`).
- Re-verified `code/verify_alon_moran_2608_21579.py` (`python3 -I -B`, `TOTAL=123 FNV1A_64=3b3468130b8053a1`, `--negative 1|2|3` exit 1), `code/verify_alon_moran_2608_21579.c` (`cc -std=c99 -O2 -Wall -Wextra -Werror`, identical stdout, `--negative 1|2|3` exit 1), and `code/check_independent_conditional_noise.py` (`python3 -I -B`, `CHECKS=52491 FAILS=0`, `--mutate 1|2|3` exit 1).
- Lean 4 was not installed in this environment; `.lean` file preserved verbatim.
- Verified pre-Abstract header gate and zero internal-term leaks, refreshed `SHA256SUMS`, and rebuilt ZIP outside the package folder.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25617406
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## 1.0.3 delta (2026-12-25)
- Applied Must-Fix 1–2, Recommended 1–4, Upgrades 1–2, Optional 2 (`CITATION.cff` `type: article`), and metadata hygiene (`pdfauthor`, topical `pdfkeywords`, `.com · .org`, `Version 1.0.3`). Verification scripts and Lean 4 file unchanged from 1.0.0.
- Recompiled `paper/main.pdf` (3-pass `pdflatex`, 0 errors, 0 Overfull hboxes, 0 bbox right-margin overflows, 10 pages A4, 442,582 bytes candidate, SHA-256 `ee03f4a222fe9d42b34be6164319e32673117b932d72dbc6f648df3a16d40886`; deposited file re-typeset with Tectonic, 142,613 bytes, SHA-256 `a1a25257a11bb31ec0cdd9d939adfe280f03c65792681aeeb814d1ead801cb1e`).
- Re-verified `code/verify_alon_moran_2608_21579.py` (`python3 -I -B` and `-O`, byte-identical, `TOTAL=123 FNV1A_64=3b3468130b8053a1`, `--negative 1|2|3` exit 1), `code/verify_alon_moran_2608_21579.c` (`gcc -std=c99 -O2 -Wall -Wextra -Werror`, 0 warnings, byte-identical to Python, `--negative 1|2|3` exit 1), and `code/check_independent_conditional_noise.py` (`python3 -I -B` and `-O`, byte-identical, `CHECKS=52491 FAILS=0`, `--mutate 1|2|3` exit 1).
- Lean 4 CLI is not installed in this environment; `.lean` file preserved verbatim.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25632194
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## 1.0.4 delta (2026-12-26)
- Reconciled v1.0.3 deposited PDF record in `README.md` and `RUN_RECORD.md` (`142,613` bytes as deposited via Tectonic/xdvipdfmx, SHA-256 `a1a25257a11bb31ec0cdd9d939adfe280f03c65792681aeeb814d1ead801cb1e`, vs. the `442,582`-byte pdflatex candidate, SHA-256 `ee03f4a222fe9d42b34be6164319e32673117b932d72dbc6f648df3a16d40886`).
- Cleaned `paper/main.tex` metadata and p. 1 header: topical `pdfkeywords` only (removed brand/org terms), added `www.transoperability.org` alongside `www.transoperability.com`, bumped date/version to `December 26, 2026 Version 1.0.4`, removed own-version DOI line and all raw URL-wrapping macros (retaining Concept DOI `10.5281/zenodo.25585333` and previous version `1.0.3: 25632194`, `1.0.2: 25617406`).
- Applied uniform `\max\{1,\,\cdot\}` in Summary item 1 and Open Questions (`Settled`), and added explicit strong-adversary median-bound note after Theorem 3(a).
- Tightened CLI argument validation in `code/verify_alon_moran_2608_21579.py`, `code/verify_alon_moran_2608_21579.c`, and `code/check_independent_conditional_noise.py` so unrecognized or invalid flags print usage to stderr and exit with code 2.
- Recompiled `paper/main.pdf` (3-pass `pdflatex`, 0 errors, 0 warnings, 0 Overfull hboxes, 10 pages A4, 442,797 bytes, SHA-256 `a62f310a0ef255a1fd1ad46407ef85d30796899e3db893b8556149bdb5df8866`).
- Re-verified `code/verify_alon_moran_2608_21579.py` (`python3 -I -B` and `-O`, byte-identical, `TOTAL=123 FNV1A_64=3b3468130b8053a1`, `--negative 1|2|3` exit 1, `--bogus` and `--negative 9` exit 2), `code/verify_alon_moran_2608_21579.c` (`gcc -std=c99 -O2 -Wall -Wextra -Werror`, 0 warnings, byte-identical to Python, `--negative 1|2|3` exit 1, `--bogus` and `--negative 9` exit 2), and `code/check_independent_conditional_noise.py` (`python3 -I -B` and `-O`, byte-identical, `CHECKS=52491 FAILS=0`, `--mutate 1|2|3` exit 1, `--bogus` and `--mutate abc` exit 2).
- Lean 4 CLI is not installed in this environment; `.lean` file preserved verbatim.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25644789
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
