# Iterated Realization Graphs: Depth-3 Termination Dichotomy and Exponential Divergence (`1.0.0`)

Reproduction archive for Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`, `www.transoperability.com`).

## Contents

- `main.tex`: LaTeX source of the manuscript (`8` pages, A4).
- `iterated-realization-graphs_1.0.0.pdf`: compiled manuscript PDF (SHA-256: `1c09bf3896440220cc5352050bf0bd5aa758419aca1bdbec9f418351efc77012`).
- `verify_iterated_realization.py`: standalone pure-integer Python 3 verifier (`CHECK1`--`CHECK5`, zero floats, zero true divisions, zero bitwise operators, imports only `sys`, fail-closed CLI).
- `verify_iterated_realization.c`: standalone pure-integer ISO C99 verifier matching `verify_iterated_realization.py` byte-for-byte.
- `verify_n9_scan.py`: reproduces the n = 9 scan of Proposition 5.1(1).
- `verify_iterated_realization.lean`: pure-`Init` Lean 4 formalization (`24` theorems, zero `sorry`, zero external dependencies) for independent Lean 4 kernel checking.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction Commands

Run from the extracted top folder:

```bash
python3 -I -S -B -W error verify_iterated_realization.py
python3 -I -S -B -O -W error verify_iterated_realization.py
python3 -I verify_n9_scan.py
gcc -std=c99 -Wall -Wextra -Werror -pedantic -O3 verify_iterated_realization.c -o verify_iterated_realization
./verify_iterated_realization
for k in 1 2 3 4; do python3 -I -S -B verify_iterated_realization.py --negative "$k"; done
sha256sum -c SHA256SUMS
```

To check the Lean 4 formalization in an environment with Lean 4 installed:

```bash
lean -DwarningAsError=true verify_iterated_realization.lean
```

## Build Parity

From the extracted top folder, compile `main.tex` deterministically with three passes of `pdflatex`:

```bash
SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The candidate PDF inside this archive is byte-identical to the accompanying standalone PDF.

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25864922
