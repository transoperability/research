# Frobenius Collapse of the Heptacosic Layer Modulo 3^82: Complete 54/54 Support of Q243(sigma)^25 mod 243 and the Twin Repunit Tower at m=69

Version: **1.0.2** (Concept DOI: `10.5281/zenodo.25540196`; prior released v1.0.0: `10.5281/zenodo.25540197`)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID `0009-0007-6512-3326`

## Contents
- `paper/main.tex` — LaTeX source (A4, 5 pages).
- `paper/main.pdf` — Compiled PDF.
- `paper/fig1_heptacosic_3p82.pdf` — Figure 1 vector PDF.
- `paper/generate_fig.py` — Portable Python script regenerating Figure 1.
- `verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py` — Pure-stdlib exact integer verifier (`--mutate {1|2|3}`, `--negative`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
Full exact verification (dual-mode `-I -B` and `-I -B -O`):
```bash
python3 -I -B verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py
```
Negative controls (`--mutate 1|2|3` or `--negative` exit `1`; unknown args exit `2`):
```bash
python3 -I -B verification/verify_mod1330279464729113309844748891857449678409_heptacosic.py --mutate 1
```
Verify checksums:
```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615190
