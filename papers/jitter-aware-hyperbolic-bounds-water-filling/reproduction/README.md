# Jitter-Aware Hyperbolic Bounds, Water-Filling Per-Vector Thresholds, and the Single-Jitter Phase Transition under Rate-Monotonic Scheduling

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY; ORCID `0009-0007-6512-3326`)
- **Websites:** `https://www.transoperability.com` · `https://www.transoperability.org`
- **Version:** 1.0.1 (December 2026)
- **Concept DOI (all versions):** `https://doi.org/10.5281/zenodo.25615816`
- **Previous version (1.0.0) DOI:** `https://doi.org/10.5281/zenodo.25615817`

## Contents

- `jitter_hyperbolic_rms_1.0.1.pdf` — Compiled manuscript (8 pages; SHA-256 `3da64aebe370052ba74154306ab6ffc097370dc9a2f1ffe680ae4c78f60a7fce`)
- `main.tex` — LaTeX source for Version 1.0.1
- `fig_jitter_bounds.pdf` — Vector figure (asymptotic single-jitter bound and $n = 2$ phase transition)
- `verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py` — Exact integer/rational Python verification suite (Suites A–D)
- `verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.c` — Independent ISO C99 verification suite (Suites A–D)
- `rta.py` — Independent exact response-time checker (29,413 random integer task sets)
- `DeppertJansenLoosePirottonSchiller261235888JitterHyperbolic.lean` — Archival Lean 4.35.0 algebraic certificate (12 theorems, zero imports, no `sorry`, not re-compiled locally)
- `verify_python.out` and `verify_c99.out` — Reference verification outputs (`TOTAL_FNV1A_64=c4c1c6a2d82ea3e8`)
- `RUN_RECORD.md` — Local build and verification log
- `CHANGELOG.md` — Version history
- `CITATION.cff` — Citation metadata (Concept DOI)
- `SHA256SUMS.txt` — SHA-256 checksum manifest

## Reproduction

```bash
sha256sum -c SHA256SUMS.txt

python3 -I -B verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py > py.out
python3 -O    verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py > pyO.out
diff -u verify_python.out py.out
diff -u py.out pyO.out
python3 -I -B verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py --negative # exits 1
python3 -I -B verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.py --bogus    # exits 2

gcc -O2 -Wall -Wextra -o verify_c99 verify_deppert_jansen_loose_pirotton_schiller_2612_35888_jitter_hyperbolic.c
./verify_c99 > c99.out
diff -u verify_c99.out c99.out
diff -u py.out c99.out
./verify_c99 --negative # exits 1
./verify_c99 --bogus    # exits 2

python3 -I -B rta.py
```

These suites verify finite instances of Theorems 1–4 and do not replace the general proofs in `jitter_hyperbolic_rms_1.0.1.pdf`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25651302
