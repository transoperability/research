# MOD834385168331080533771857328695283-DOCOSIC (1.0.1)

Exact 3-adic docosic closure ($m = 22$, mod $9$), sole multiple of $3$ in $Q_9(\sigma)^{22} \bmod 9$ (and lift to $Q_{27}(\sigma)^{22} \bmod 27$), and $B = 3^{14}$ evaluation for $y(\sigma) = (1 + \sigma/2 + 54\,Q(\sigma))^{1/2}$ modulo $3^{69} = 834385168331080533771857328695283$.

## Contents
- `paper/main.tex`, `paper/main.pdf`: Revised manuscript source and compiled A4 PDF (5 pages).
- `paper/generate_fig.py`, `paper/fig1_docosic_3p69.pdf`: Portable plotting script (plots hardcoded verified residues; not an independent verification) and output PDF.
- `verification/verify_mod834385168331080533771857328695283_docosic.py`: Standalone read-only pure-stdlib verifier (`fractions`, `math`, `sys`).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`: Package metadata and checksums.

## Verification
```bash
# Full suite (77/77 checks; ~161 s because of the B = 3^14 loop)
python3 -I -B verification/verify_mod834385168331080533771857328695283_docosic.py
python3 -I -B -O verification/verify_mod834385168331080533771857328695283_docosic.py

# Fast suite skipping the B = 3^14 block (59/59 checks; < 1 s)
python3 -I -B verification/verify_mod834385168331080533771857328695283_docosic.py --skip-b

# Mutation controls (each exits with code 1) and unknown-arg check (exits with code 2)
python3 -I -B verification/verify_mod834385168331080533771857328695283_docosic.py --mutate 1 --skip-b
python3 -I -B verification/verify_mod834385168331080533771857328695283_docosic.py --mutate 2 --skip-b
python3 -I -B verification/verify_mod834385168331080533771857328695283_docosic.py --mutate 3
python3 -I -B verification/verify_mod834385168331080533771857328695283_docosic.py --bogus

# Checksums
sha256sum -c SHA256SUMS
```

Prior released version (1.0.0): https://doi.org/10.5281/zenodo.25542999
Concept DOI: https://doi.org/10.5281/zenodo.25542998

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622192
