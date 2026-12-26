# Local Build and Verification Record — Version 1.0.1

- **Manuscript:** `jitter_hyperbolic_rms_1.0.1.pdf` (8 pages)
- **PDF SHA-256:** `3da64aebe370052ba74154306ab6ffc097370dc9a2f1ffe680ae4c78f60a7fce`
- **LaTeX build:** 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` — 0 warnings, 0 overfull/underfull boxes.

## Verification Results

1. **Python verifier (`verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py`)**
   - `python3 -I -B`: exit `0`, stderr `0` bytes, `SUMMARY A=6 A_DOM=6 B=2 C=7 D=6`, `TOTAL_FNV1A_64=c4c1c6a2d82ea3e8`.
   - `python3 -O`: exit `0`, stderr `0` bytes, bit-identical stdout to `-I -B`.
   - `--negative`: exit `1`, `NEGATIVE_CONTROL NEG1=1 NEG2=1 NEG3=1`.
   - `--bogus`: exit `2`, usage message on stderr.
2. **ISO C99 verifier (`verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.c`)**
   - Compiled with `gcc -O2 -Wall -Wextra`: 0 compiler warnings.
   - Standard run: exit `0`, stderr `0` bytes, bit-identical stdout to `verify_python.out` (`TOTAL_FNV1A_64=c4c1c6a2d82ea3e8`).
   - `--negative`: exit `1`, `NEGATIVE_CONTROL NEG1=1 NEG2=1 NEG3=1`.
   - `--bogus`: exit `2`, usage message on stderr.
3. **Independent exact RTA checker (`rta.py`)**
   - `python3 -I -B rta.py`: exit `0`, `29413` task sets passing the global hyperbolic corollary (`4415` with product `> 1.9`), `0` failing exact RTA.
4. **Archival Lean file (`DeppertJansenLoosePirottonSchiller261235888JitterHyperbolic.lean`)**
   - Included unmodified as an archival Lean 4.35.0 certificate (12 theorems, zero imports, no `sorry`); `lean` is not installed in the local build environment, so it was not re-compiled locally.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25651302
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
