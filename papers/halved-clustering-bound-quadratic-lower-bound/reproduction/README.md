# Asymptotically halved clustering bound and quadratic block-omission lower bound for chordal-partition Hadwiger colouring

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Website: https://www.transoperability.com  
Version: 1.0.3 (January 1, 2027; supersedes v1.0.2, https://doi.org/10.5281/zenodo.25849871; v1.0.1, https://doi.org/10.5281/zenodo.25838962; v1.0.0, https://doi.org/10.5281/zenodo.25827980; concept DOI 10.5281/zenodo.25827979)  
Keywords: Hadwiger conjecture, chordal partitions, clustered colouring, fractional colouring, Latin square, B2AGI, Transoperability, Theory of Transoperability, ToT  
License: CC-BY-4.0

## Replay

From the unpacked directory:

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verify_fractional_hadwiger_clustering.py
python3 -I -S -B -O -W error verify_fractional_hadwiger_clustering.py
```

Both modes produce identical stdout (239 bytes, SHA-256 `e5e1ade5c009bd0dbf702e9d049d7aa84ef34cd8c8c7f1be6f3ec0d11c07a3d0`) with exit code 0 and 0-byte stderr. Negative controls (`--negative 1` through `--negative 4`) each exit with code 1; `--bogus` exits with code 2.

## Contents

- `paper/main.pdf` (123144 bytes, 7 pp. A4, SHA-256 `a7a9f1185a35bfec1487ab19e2ae6f99d66c5198f0664ba5fc9deec3f43f56e4`)
- `paper/main.tex` (30522 bytes, SHA-256 `c48f0356047ab2af53be4d5817a401e6399653d42021ee8dd510c81adf6fa859`)
- `verify_fractional_hadwiger_clustering.py` (20337 bytes, SHA-256 `79e84e47e9c51ae257e82422181bb2a6be51798d6a1cac58429b2ef1c2eee7ff`)
- `README.md`, `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS` (root-relative checksum manifest)

## Use of AI tools.

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25856460
