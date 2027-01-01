# Run Record (`1.0.0`)

- **Date:** 2027-01-01
- **Candidate build engine:** `pdfTeX-1.40.24` (`SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`, 3 passes x 2 clean build directories)
- **Candidate build scope:** Pre-deposit candidate build recorded below; downstream DOI-stamped release builds are recorded at deposit time.
- **Candidate PDF SHA-256 (`iterated-realization-graphs_1.0.0.pdf`):** `1c09bf3896440220cc5352050bf0bd5aa758419aca1bdbec9f418351efc77012` (`8` pages, A4, `122,398` bytes)

## Commands Executed

Run from the extracted top folder:

1. `python3 -I -S -B -W error verify_iterated_realization.py` and `python3 -I -S -B -O -W error verify_iterated_realization.py`
   - Exit status: `0` / `0`, stderr empty, stdout byte-identical (`413` bytes, SHA-256: `b7f824adda3b1c110a6c2bb53f0a8ddc4c44b2b04175e01f2d4f504c74dde4f1`).
   - Output:
     - `CHECK1_C4_EXTENSIONS_JUMP PASS counts=3,3,6,7,6,31,15`
     - `CHECK2_LOCAL_2SWITCH_INCREMENTS PASS m=2,2,4,2 am=6,4,4,2 aa=8 bb=4 a0=8`
     - `CHECK3_BOUNDARY_N6_AND_N7_B1 PASS n6_valid=23 n6_min=6 n7_b1_valid=6 n7_b1_min=12`
     - `CHECK4_DEPTH3_AND_DIVERGENCE_ORBITS PASS d2=OK d3_c4=4,3,1 d3_k122=5,3,1 div=15,70,70`
     - `CHECK5_PERFECT_HORIZON_AND_PRIMALITY PASS primes=OK sub5=792 c5=0 c7=OK`
     - `ALL_5_CHECKS_PASS_ITERATED_REALIZATION_GRAPHS`
   - AST audit: `floats=0`, `asserts=0`, `truedivs=0`, `bitops=0`, `imports=['sys']`.
   - Negative controls (`--negative 1..4`): exit status `1` on all four.
   - Invalid flags (`--bogus`, `--negative`, `--negative 5`, `--negative abc`): exit status `2` on all four.
2. `gcc -std=c99 -Wall -Wextra -Werror -pedantic -O3 verify_iterated_realization.c -o /tmp/c_opt && /tmp/c_opt`
   - Exit status: `0`, stderr empty, stdout byte-identical to Python (`413` bytes, SHA-256: `b7f824adda3b1c110a6c2bb53f0a8ddc4c44b2b04175e01f2d4f504c74dde4f1`).
   - Negative controls (`--negative 1..4`): exit status `1` and stdout byte-identical to Python on all four; invalid flags exit `2`.
3. `SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 passes x 2 clean builds)
   - Deterministic PDF SHA-256 match (`1c09bf3896440220cc5352050bf0bd5aa758419aca1bdbec9f418351efc77012`), `8` pages A4, zero LaTeX warnings.
4. `sha256sum -c SHA256SUMS` (fresh unpack check): all archived files verified `OK`.

5. `python3 -I verify_n9_scan.py` (and `-O`): exit status `0`, prints `947 133 814 5` and all five C_5-free prime sequences with zero induced odd holes or odd antiholes (`11, 13, 13, 11, 7`).

## Environment Scope Disclosure

- This offline candidate build environment includes Python 3, GCC (ISO C99), and TeX Live (`pdfTeX-1.40.24`), and does not include a Lean 4 binary.
- Accordingly, `verify_iterated_realization.lean` (`24` pure-`Init` theorems, zero `sorry`) is included as source for independent Lean 4 kernel checking, while `verify_iterated_realization.py` and `verify_iterated_realization.c` were compiled and executed locally.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25864922
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file iterated-realization-graphs_1.0.0.pdf was typeset again with its DOI: 122398 bytes, SHA-256 1c09bf3896440220cc5352050bf0bd5aa758419aca1bdbec9f418351efc77012. SHA256SUMS lists the deposited bytes.
