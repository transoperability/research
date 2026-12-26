# Reproducibility and Build Record (v1.0.2)

- **Date (UTC)**: 2026-12-23
- **Version**: 1.0.2 (post-release review of v1.0.1)
- **Concept DOI**: `10.5281/zenodo.25301368`
- **Previous public versions**: v1.0.1 (`10.5281/zenodo.25548282`), v1.0.0 (`10.5281/zenodo.25301369`)
- **Bounded-support baseline (separate record)**: Concept DOI `10.5281/zenodo.24898672`, v1.0.1 `10.5281/zenodo.24984496`
- **Update trigger**: Post-release review fixes (concept DOI correction, References section, Theorem 1/2/4 proof steps, house metadata hygiene)
- **Verification** (`verification/verify.py`, byte-identical to v1.0.1):
  - `python3 -I -S -B -W error verification/verify.py` -> exit 0, empty stderr
  - `python3 -I -S -B -O -W error verification/verify.py` -> exit 0, empty stderr, identical stdout:
    `HALF_LINE_DICHOTOMY_PASS laws=210 lower4=1260 lower5=1050 asymp3=171 asymp4=105 pinned3=39 pinned4=105 neg_ctrl=1`

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25602196
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
