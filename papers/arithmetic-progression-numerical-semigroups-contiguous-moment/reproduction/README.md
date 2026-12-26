# Arithmetic-Progression Numerical Semigroups, Contiguous-Moment Zonotopes, and Endpoint-Controlled Box-Cap Frobenius Windows

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Version:** 1.0.2 | **Concept DOI:** `10.5281/zenodo.25447781` | **Previous version (1.0.1):** `10.5281/zenodo.25510572` | **License:** CC-BY-4.0

## Contents

- `apbox_frob_boundary_1.0.2.pdf` — Compiled manuscript (A4, 9 pages, 426917 bytes, SHA-256 `4aaed038ea6fab325fbd107dae9b629e03b91dec70922ed33fbdb5f88b13f483`).
- `main.tex` — LaTeX source of the manuscript.
- `fig_apbox_frob.pdf` — Two-panel vector figure (contiguous-moment zonotope and concave chord-length extinction profile).
- `verify_apbox_frob.py` — Standalone pure-Python exact integer/rational verifier (`fractions` and `sys` only; zero floating-point operations, zero `assert` statements, strict CLI flag guard).
- `REPRODUCE.md` — Step-by-step reproduction instructions.
- `CHANGELOG.md` — Summary of revisions from Version 1.0.1 to Version 1.0.2.
- `RUN_RECORD.txt` — Reproducible dual-mode verification and deterministic PDF build metadata log.
- `CITATION.cff` — Machine-readable citation metadata.
- `manifest.json` — Machine-readable file inventory with exact byte sizes and SHA-256 digests.
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged files.

## Verification

Run the standalone verifier in isolated normal and optimized modes, plus the intentional corruption and invalid-flag checks (both exit with code `2`):

```bash
python3 -I -S -B -W error verify_apbox_frob.py
python3 -I -S -B -O -W error verify_apbox_frob.py
python3 -I -S -B verify_apbox_frob.py --negative
python3 -I -S -B verify_apbox_frob.py --bogus
sha256sum -c SHA256SUMS.txt
```

Concept record: https://doi.org/10.5281/zenodo.25447781

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648072
