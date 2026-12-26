# Exact Angular-Defect Variance and Stone–Wales Step Laws for Fullerene Polyhedra

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
Web: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `fullerene_angular_defect_variance_sw_step_law.tex`: Self-contained LaTeX manuscript source.
- `fullerene_angular_defect_variance_sw_step_law.pdf`: Compiled PDF manuscript.
- `verify_fullerene_angular_defect.py`: Standalone Python 3.9+ exact rational (`fractions.Fraction`) verification script covering all six mathematical gates.
- `SHA256SUMS`: SHA-256 checksums for all deliverable files.

## Clean-Room Reproducibility

1. Verify checksums:
   ```bash
   sha256sum -c SHA256SUMS
   ```
2. Run the exact rational verifier in both standard and optimized modes (must produce identical output and exit code `0`):
   ```bash
   python3 -I -B verify_fullerene_angular_defect.py
   python3 -I -B -O verify_fullerene_angular_defect.py
   ```
3. Recompile the PDF from LaTeX source:
   ```bash
   pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode fullerene_angular_defect_variance_sw_step_law.tex
   pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode fullerene_angular_defect_variance_sw_step_law.tex
   ```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141147
