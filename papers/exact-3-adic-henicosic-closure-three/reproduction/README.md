# Exact 3-adic Henicosic Closure and Three-Tier Bipartite Mod-27 Structure Modulo 3^67

Version: **1.0.1** (Concept DOI: `10.5281/zenodo.25543220`; prior released v1.0.0: `10.5281/zenodo.25543221`)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID `0009-0007-6512-3326`

## Contents
- `paper/main.tex` — LaTeX source (A4, 5 pages).
- `paper/main.pdf` — Compiled PDF.
- `paper/fig1_henicosic_3p67.pdf` — Figure 1 vector PDF.
- `paper/generate_fig.py` — Portable Python script regenerating Figure 1.
- `verification/verify_mod92709463147897837085761925410587_henicosic.py` — Pure-stdlib exact integer verifier (`--skip-b`, `--mutate {1|2|3}`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
Fast exact series verification (dual-mode `-I -B` and `-I -B -O`):
```bash
python3 -I -B verification/verify_mod92709463147897837085761925410587_henicosic.py --skip-b
```
Regenerate Figure 1 and compile PDF:
```bash
python3 -I -B paper/generate_fig.py
cd paper && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex
```
Verify checksums:
```bash
sha256sum -c SHA256SUMS
```
Note: Running the full `B = 3^14 = 4782969` shifted-factorial loop (omitting `--skip-b`) can exceed 350 s in typical VMs; see `RUN_RECORD.md`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622270
