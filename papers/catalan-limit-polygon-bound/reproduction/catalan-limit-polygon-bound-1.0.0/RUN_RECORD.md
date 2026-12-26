# Run Record (Version 1.0.0)

Date: 2026-12-26

## Build Artifacts

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| `paper/paper.pdf` (8 pp., A4) | 378810 | `608c409c03ecac15bc99ee2e9c44c662d6128b02fdc34f78785e7ed27b13a867` |
| `paper/paper.tex` | 29195 | `004ff9c22e605b18fe484d5ef5ac1923c3facf1213f29d09dd06dc35f73a25e3` |
| `verifiers/verify_lorentzian_rank2_catalan.py` | 19591 | `6e0728939ad8abe84295e21d07d7bc43638f5cc29e3425aa9ba3b3c9d206acfe` |
| `verifiers/verify_lorentzian_rank2_catalan_c99.c` | 22978 | `7439e182846f1d643b84d39ba33ecc586bf3f9fd380f5315d552c133133806df` |
| `verifiers/lorentzian_rank2_catalan.lean` | 13328 | `d7ac2571c82bf24a0658c02bba43b9940aac34ea98753efc97c81d2ae09fa5d9` |

## Commands and Results

1. **LaTeX build (3-pass `pdflatex`):**
   - `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` (3 passes)
   - Result: 8 pages, A4, zero errors, zero warnings, zero overfull/underfull hboxes, zero undefined references.

2. **Python 3 integer verifier (dual mode):**
   - `python3 -I -S -B -W error verifiers/verify_lorentzian_rank2_catalan.py` -> exit 0, stderr 0 bytes.
   - `python3 -I -S -O -B -W error verifiers/verify_lorentzian_rank2_catalan.py` -> exit 0, stderr 0 bytes, 0-byte diff vs. non-`-O`.
   - Output digest: `OUTPUT_DIGEST_64=d3d1d467c42a7f78`.
   - Negative tests `--negative 1..4` -> exit 1 on all four cases.

3. **ISO C99 integer verifier:**
   - `gcc -std=c99 -O3 -Wall -Wextra -Werror verifiers/verify_lorentzian_rank2_catalan_c99.c -lm -o verify_c99` -> exit 0.
   - `./verify_c99` -> exit 0, stderr 0 bytes, 0-byte diff vs. Python output (`OUTPUT_DIGEST_64=d3d1d467c42a7f78`).
   - Negative tests `--negative 1..4` -> exit 1 on all four cases.

4. **Lean 4 file (`verifiers/lorentzian_rank2_catalan.lean`):**
   - Not re-run in this packaging environment (`lean` executable not installed).
   - Upstream Lean 4.35.0 compilation (`lean -DwarningAsError=true`) exited 0 with no `sorry` and axioms at most `propext` and `Quot.sound` (eleven integer/algebraic theorems; decimal brackets for pi, ln 2, G, and sqrt(5) are passed as inputs).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25646351
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
