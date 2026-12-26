# Star or ring, strict or weak: how one defector spreads under majority rules

**Version:** 1.0.3 (2026-12-26)
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
**Website:** https://www.transoperability.com/ · https://www.transoperability.org/
**Concept DOI:** `doi:10.5281/zenodo.25526355`
**Previous version (v1.0.2):** `doi:10.5281/zenodo.25629368`

## Contents
- `paper.tex` — LaTeX source for the manuscript.
- `star-or-ring-strict-or-weak_1.0.3.pdf` — compiled PDF (6 pages, A4).
- `verify_majority_cascades.py` — stdlib-only exact verifier (`python3 -I -B`, read-and-print only). Covers stars/rings `n=3..40`, all `1,440` labeled trees `n=3..6`, `n=1,2` trees, spider `S(2,3,4)`, 5 `d>=3` regular graphs, PGG window, triangular prism (6/15), `Q_3` (0/28, 32/56), `Q_4` (0/120, 144/560), and `K_{1,3}` two-leaf weak pincer.
- `verify_majority_cascades.log` — recorded verification output (dual-mode, negative control, and invalid-flag check).
- `raw/` — background reference scripts (not run during verification).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducing the verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_majority_cascades.py
python3 -I -B -O verify_majority_cascades.py
python3 -I -B verify_majority_cascades.py --negative-check
python3 -I -B verify_majority_cascades.py --bogus
```
The first two commands print `MAJORITY_CASCADES_PASS` with byte-identical output and exit code `0`. The third command intentionally tests a false claim on a leaf seed of the star `K_{1,7}` and exits with status `1`. The fourth command rejects unrecognized arguments and exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643072
