# Divisor Spectra for Single-Orbit Cut Rescues and the Exact Residue-Class Law for One-Vertex Symmetry Breaking

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.1 (`doi:10.5281/zenodo.25511231`)  
**Previous version:** `doi:10.5281/zenodo.25404659`  
**License:** CC-BY-4.0  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `orbitspec_1.0.1.pdf` — Compiled manuscript (9 pages, 408489 bytes, SHA-256 `c35e82c430536751a47f6a49877b92bc872f7b17e8e0a73b2dd55b019e15cc75`).
- `orbit-spectrum-residue-law.tex` — Complete LaTeX source.
- `verify_orbit_spectrum.py` — Pure standard-library exact-rational verifier (`fractions.Fraction`, zero floats, zero `assert`, byte-identical to Version 1.0.0, SHA-256 `ff5d32e56c53c9804c62f259214c270271e09813213a8e7bca36cd6a9f3eaab5`).
- `CITATION.cff` — Citation File Format 1.2.0 metadata.
- `LICENSE` — CC-BY-4.0 license text.
- `RUN_RECORD.txt` — Exact build and verification record.
- `SHA256SUMS.txt` — Cryptographic manifest for all archive members (excluding itself).

## Changes from Version 1.0.0

- Corrected the sporadic `(50, 17)` single-orbit weight in Proposition 5.1(4) and its proof from `(34000/3) b` (and `125000/(441 a)`) to `(17000/3) b = 903125/(147 a)`.
- Corrected the `q = 2` single-orbit `B`-split example weight in Section 3 from `(2pa/(p-1)) T_(1,1,0)` to `2pa T_(1,1,0)`.
- Added an explicit proof in Proposition 5.1(3) that consecutive pairs `(q+1, q)` admit no `J_A = 1` realization, clarified divisibility-minimal moduli in Table 1's caption, and updated publication metadata.

## Verification

```bash
python3 -I -S -B verify_orbit_spectrum.py
python3 -I -S -B -O verify_orbit_spectrum.py
python3 -I -S -B verify_orbit_spectrum.py --negative
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25511231
