# Well depths and relaxation rates in the Schlögl model (v1.0.1)

- **Author:** Henry Chan Jung (Independent Researcher, Seoul, Republic of Korea · B2AGI · TRANSOPERABILITY)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Web:** https://www.transoperability.com · https://www.transoperability.org
- **Concept DOI:** https://doi.org/10.5281/zenodo.25141140
- **Prior Version (v1.0.0):** https://doi.org/10.5281/zenodo.25141141

## Archive Contents

- `paper/main.tex`: Self-contained LaTeX source for v1.0.1.
- `paper/fig1_schlogl_bistability.pdf`: Vector figure included in the manuscript.
- `paper/main.pdf`: Compiled PDF manuscript (byte-identical to companion `Jung_2026_schlogl-bistability.pdf`).
- `verification/verify_schlogl_bistability.py`: Standalone Python 3.9+ pure-integer exact rational verifier covering Theorems 1–4, rejection checks, and an internal AST hygiene audit.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.md`: Build instructions and verification output.
- `SHA256SUMS`: SHA-256 digests for every file except SHA256SUMS itself.

## Clean-Room Reproducibility

1. Verify file integrity:
   ```bash
   sha256sum -c SHA256SUMS
   ```
2. Run the pure-integer verifier in both standard and optimized modes (must produce byte-identical output and exit code `0`):
   ```bash
   python3 -I -B verification/verify_schlogl_bistability.py
   python3 -I -B -O verification/verify_schlogl_bistability.py
   ```
3. Recompile the manuscript PDF:
   ```bash
   cd paper
   pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
   pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
   ```

## Formalization Disclosure

No Lean 4 formalization is included in this release; verification rests on the analytical proofs in `paper/main.tex` and the pure-integer Python verifier.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25221618
