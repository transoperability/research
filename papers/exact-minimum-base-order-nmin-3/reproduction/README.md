# SELF-24763403-H111 (1.0.2)

**Title:** The Exact Minimum Base Order $n_{\min}(3)=14$ and Impossibility of Global Inverted-U Profiles for Uniform Blow-Up Defect Ratios of $C_4$-Free Graphs

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

**Predecessor:** Resolves Open Questions #1 and #3 of `SELF-24763403-H110 (1.0.1)`.

## Contents
- `main.tex`: LaTeX source (3 pp. A4).
- `main.pdf`: Compiled PDF.
- `verify_h111.py`: Standalone pure-integer/rational Python verifier (zero assertion statements, zero `float` calls).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Version history.
- `SHA256SUMS`: SHA-256 digests of the 6 packaged files above.

## Reproduction
```bash
python3 -I -S -B verify_h111.py
python3 -I -B -O verify_h111.py
```
Both commands return byte-identical output and exit code `0`.

Concept DOI: https://doi.org/10.5281/zenodo.25441681
Prior published v1.0.1: https://doi.org/10.5281/zenodo.25445289
Prior published v1.0.0: https://doi.org/10.5281/zenodo.25441682

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25509224
