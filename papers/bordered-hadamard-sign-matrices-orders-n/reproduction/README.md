# Bordered Hadamard Sign Matrices in Orders n = 1 (mod 4) (1.0.3)

**Title:** Bordered Hadamard Sign Matrices in Orders $n \equiv 1 \pmod 4$: Mod-$4$ Congruence Tightening, Barba-Bound Gap, and One-Step Sign Fixed Points  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com/` · `https://www.transoperability.org/`)  
**Previous version:** `10.5281/zenodo.25301596` (v1.0.0; Concept DOI `10.5281/zenodo.25301595`; Companion $n \equiv 3$ study: Concept DOI `10.5281/zenodo.24887370`, baseline v1.0.1 `doi:10.5281/zenodo.24986514`)

## Repository Layout
- `paper/main.tex`, `paper/main.pdf`: 3-page manuscript (built via 3-pass `pdflatex`).
- `verification/verify_bordered_hadamard_barba.py`: Pure-integer, division-free, read-only verifier checking parity, mod-$4$ congruence, $\ell_2$, and $\max_v\|Rv\|_1$ exhaustively for Sylvester $H_4, H_8, H_{16}$, Paley Type I $H_{12}$, and an explicit order-$16$ non-bent Hadamard counterexample ($\max_v\|Rv\|_1 = 56$, $|\det X_{17}| = 19{,}327{,}352{,}832$, $\det^2/B_{17}^2 = 27/44$), exhaustive one-step fixed-point counts for $H_4$ ($16/16$), $H_8$ ($256/256$), and $H_{16}$ ($51{,}200/65{,}536$), exact Bareiss determinants and $T(v)$ on one canonical witness per core, and two negative controls (`--negative` exits 1).
- `witnesses/bordered_hadamard_witnesses.json`: Deterministic witness and determinant summary records.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Verification Replay
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_bordered_hadamard_barba.py
python3 -I -S -B -O -W error verification/verify_bordered_hadamard_barba.py
python3 -I -S -B -W error verification/verify_bordered_hadamard_barba.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25549714

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617535
