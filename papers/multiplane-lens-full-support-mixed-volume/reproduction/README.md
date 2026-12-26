# A transfer matrix for the full-support mixed volume of a multiplane point-mass lens system

**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/`, `https://www.transoperability.org/`), ORCID `0009-0007-6512-3326`  
**Version:** `1.0.4` | **DOI:** `doi:10.5281/zenodo.25648414` | **Previous version:** `doi:10.5281/zenodo.25548405` (v1.0.3; concept: `doi:10.5281/zenodo.25066068`) | **License:** CC-BY-4.0

## Contents

- `multiplane-lens-full-support-mixed-volume_1.0.4.pdf` — Typeset manuscript (7 pages).
- `paper/main.tex` — Complete LaTeX source.
- `verification/verify_multiplane_mixed_volume.py` — Exact rational/integer Python 3 verifier (stdlib only: `fractions`, `itertools`, `math`, `sys`; zero floats, zero `assert`; supports `--negative` and `--help`).
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Version history including post-release review fixes.
- `RUN_RECORD.md` — Deterministic verification run record.
- `SHA256SUMS.txt` — SHA-256 manifest for all files in this package.

## Reproduction

Check archive integrity from the unpacked top-level folder (`multiplane-lens-full-support-mixed-volume-1.0.4/`) and run the verifier in isolated modes:

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verification/verify_multiplane_mixed_volume.py
python3 -O -I -S -B -W error verification/verify_multiplane_mixed_volume.py
python3 -I -S -B -W error verification/verify_multiplane_mixed_volume.py --negative
```

Expected default exit code: `0` (empty stderr, byte-identical stdout, SHA-256 `0e06a67d9dfbd0ab6e89de64814a8a8d510c6b9a499b797ad5bbc48ad31a7bba`).  
Expected `--negative` exit code: `2` (deliberate failure trap caught).

Concept archive: https://doi.org/10.5281/zenodo.25066068

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648414
