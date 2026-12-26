# The Parseval-Simplex Barrier for Linear Fixed-Point Codes

**Title:** The Parseval--Simplex Barrier: A Quadratic Redundancy Lower Bound, Analytic Exclusion of High-Rate $[n,k,\ge 3]$ Codes from $\mathcal{L}_3$, and Complete Classification for Redundancy $r \le 4$  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.3 (December 2026) | Concept DOI: `10.5281/zenodo.25310846` | Version DOI: `10.5281/zenodo.25585470` (pending release assignment)  
**Previous versions:** v1.0.2 (`doi:10.5281/zenodo.25552863`), v1.0.1 (`doi:10.5281/zenodo.25320974`), v1.0.0 (`doi:10.5281/zenodo.25310847`)  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/  
**License:** CC-BY-4.0

## Package Contents
- `paper/main.tex` — LaTeX source (3-pass `pdflatex`, 9 pages A4, zero warnings/overfulls).
- `paper/main.pdf` — Compiled preprint PDF (9 pages A4).
- `verification/verify_parseval_simplex.py` — Pure-integer, read-only verifier (Python 3.9+ compatible; includes `--negative` falsification probe).
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Summary of revisions across versions.
- `RUN_RECORD.md` — Deterministic verification and build record.
- `SHA256SUMS.txt` — Root SHA-256 integrity manifest covering all packaged files (excluding itself).

## Changes in Version 1.0.3
Following post-release review of Version 1.0.2:
1. Corrected the sharpness claim in Proposition 2.4 for the elementary support-covering bound $n \le 3r$: disjoint copies of the $[3,2,2]$ even-weight code have $d = 2$ (not $d \ge 3$), whereas $n = 3r$ is impossible for $d \ge 3$ and $r \ge 2$ (explicitly proved in Remark 2.5 via the single-row weight-3 support argument).
2. Upgraded the Parseval--Simplex vs. support-covering crossover in Proposition 2.4(iii) to an explicit, complete discrete proof for all $r \ge 12$ ($r^2 - 11r - 12 = (r-12)(r+1) \ge 0$) combined with direct finite verification for $r \in \{9, 10, 11\}$.
3. Added a dedicated prior-work contrast subsection (Section 1.2) comparing $\mathcal{L}_3$ with binary locally recoverable codes (LRCs) of locality $r_{\mathrm{loc}} = 2$, citing Gopalan et al. (2012), Tamo and Barg (2014), and Prakash, Lalitha, and Vijay Kumar (2014), and clarifying the exact distinction between the $r = \lceil n/3 \rceil$ LRC Singleton bound (attainable at $d = 2$) and the $d \ge 3$ all-symbol weight-3 dual-cover barrier.
4. Refined technical exposition and visuals: added an explicit proof of Remark 2.6 ($n_0(r) < 3r$ for $r \in \{3,4\}$), clarified the Fano $[7,3,4]$ vs. $[7,3,3]$ uniqueness distinction in Theorem 3.1, added column-label notation in Section 3.1, corrected the Figure 1 schematic curve for the Parseval--Simplex barrier so it visually matches Table 1 at $r = 3,4,5,6$, stated the non-zero codeword convention in Remark 4.2, and unified the manifest filename strictly to `SHA256SUMS.txt`.

## Verification Replay
```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verification/verify_parseval_simplex.py
python3 -O -I -S -B -W error verification/verify_parseval_simplex.py
python3 -I -S -B -W error verification/verify_parseval_simplex.py --negative
```
Both normal and `-O` interpreter modes produce byte-identical stdout ending in `ALL_CHECKS_PASSED` with exit code `0`; `--negative` exits with status `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25585470
