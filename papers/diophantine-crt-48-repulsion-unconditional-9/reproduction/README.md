# Correction: Refutation of the +9 Even-Redundancy Coding Bound and Exact CRT-48 Diophantine Repulsion in the Linear-Weight Cauchy-Schwarz Sieve (Version 1.0.5)

**Author:** Henry Chan Jung ([ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326), [b2agi.com](https://b2agi.com), [www.transoperability.com](https://www.transoperability.com), [www.transoperability.org](https://www.transoperability.org))
**Concept DOI:** `10.5281/zenodo.25397159`
**Supersedes:** v1.0.4 (`10.5281/zenodo.25644364`), v1.0.3 (`10.5281/zenodo.25643114`), v1.0.2 (`10.5281/zenodo.25642356`), v1.0.1 (`10.5281/zenodo.25489198`), and v1.0.0 (`10.5281/zenodo.25397160`)
**License:** CC-BY-4.0

## Summary

This Version 1.0.5 preserves the formal retraction of the Version 1.0.0--1.0.1 coding-theory bound $n_0(2m) \le k_m + 9$ ($m = 7$ refuted by Grauman and Sobolev's $[86, 72, 6]$ code giving $n_0(14) \ge 87$, and independently $n_0(14) \ge 83$ from Czerwinski and Pott's Table 2 $82$-element Sidon set; $m = 8$ refuted by Czerwinski and Pott's $192$-element Sidon set giving $n_0(16) \ge 193 > 157$), retains the unconditional CRT-48 Diophantine Repulsion Lemma and full-range $\Delta_K \ge 22$ algebraic boundary sign flip, and restores 100% archive and metadata parity.

## Archive Contents

- `crt48_repulsion_1.0.5.pdf`: Deterministically compiled A4 manuscript (6 pages, 417148 bytes, `pdfTeX-1.40.24`, 0 warnings; byte-identical to the standalone release PDF).
- `main.tex`: LaTeX source for deterministic `pdflatex` compilation.
- `verification/verify_diophantine_crt48_even_wall.py`: Standalone pure-integer Python verifier (93 exact checks; `import sys` only).
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Complete version history from v1.0.0 to v1.0.5.
- `REPRODUCE.md`: Step-by-step verification and deterministic build instructions.
- `RUN_RECORD.txt`: Recorded verification outputs, byte counts, and SHA-256 digests.
- `manifest.json`: File inventory with exact byte sizes and SHA-256 checksums.
- `SHA256SUMS.txt`: SHA-256 verification sums for all archive files.

## Quick Verification

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verification/verify_diophantine_crt48_even_wall.py
python3 -I -S -B -W error verification/verify_diophantine_crt48_even_wall.py --negative
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25646583
