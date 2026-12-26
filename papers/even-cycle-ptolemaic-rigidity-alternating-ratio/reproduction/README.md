# Even-Cycle Ptolemaic Rigidity: Alternating-Ratio Barriers, Ellipsoid Universality, and Universal Parallelotope Escape in All Even Dimensions (Version 1.0.5)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.5 (Previous version: `doi:10.5281/zenodo.25586201` (v1.0.4), v1.0.0: `doi:10.5281/zenodo.25494258`; Concept DOI: `doi:10.5281/zenodo.25404607`; License: CC-BY-4.0)

## Changes from Version 1.0.4

Following post-release review of Version 1.0.4 (`doi:10.5281/zenodo.25586201`):
- **Section 1 Alexandrov–Fenchel scope correction & Suite 11:** Replaced the false general-$n$ claim that every 2-dimensional coordinate projection-area matrix $P(K)$ lies in $\mathrm{Lor}_n^{++}$ with the exact codimension-two statement for $M_{ij} = \mathrm{Vol}_{n-2}(\pi_{[n]\setminus\{i,j\}}K)$, noted the $n=4$ index-complementation step (also cited in Proposition 5.2(i)), and added the exact $\mathbb{R}^6$ counterexample $K$ with $P_{ij}(K) \in \{1/2, 1\}$ and $n_+(P(K)) = 2$ (certified in Suite 11 of `verify_evencycle_rigidity.py`).
- **Remark 6.2 scope:** Scoped Remark 6.2 to $k = 3$ ($\mathbb{R}^6$), noting that $k = 2$ ($\dim K = 2$) satisfies $P(K) \in \mathrm{Ptol}_4$.
- **Clarifications, bibliography, and package hygiene:** Clarified the unordered-triple counting convention in Proposition 5.2(ii), added Huang–Huh–Michałek–Wang–Wang (`arXiv:2505.08881`) and the Zenodo DOI `10.5281/zenodo.25546543` for `Jung26Ptol`, cleaned `pdfkeywords`, unified the checksum manifest as `SHA256SUMS.txt`, and removed the duplicate DOI line in `README.md`.

## Contents

- `evencycle_rigidity_1.0.5.pdf` — Compiled A4 manuscript PDF.
- `main.tex` — Complete LaTeX source.
- `verify_evencycle_rigidity.py` — Standalone exact rational verifier (`fractions`, `sys` only; zero floats; zero `assert` statements; Suites 1–11 + `--negative` mode).
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.md` — Clean-room verification record.
- `SHA256SUMS.txt` — SHA-256 checksums for all other files in this package.

## Verification

Unpack into an empty directory and run:

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verify_evencycle_rigidity.py
python3 -O -I -S -B -W error verify_evencycle_rigidity.py
python3 -I -S -B -W error verify_evencycle_rigidity.py --negative   # expected exit code 2
```

Normal and `-O` runs must produce byte-identical stdout, empty stderr, exit code `0`, and final line `ALL CHECKS PASSED.`.

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25404607

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25614503
