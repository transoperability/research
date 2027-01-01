# Bezout Symmetry Breaking and the Exact Diagonally-Scaled Cut-Cone Characterization of All $S_p \times S_q$-Symmetric Lorentzian Matrices

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.2  
**Date:** January 2, 2027  
**Concept DOI:** `10.5281/zenodo.25513011`  
**Previous Version (1.0.1) DOI:** `10.5281/zenodo.25655254`  
**License:** CC-BY-4.0  
**Web:** https://www.transoperability.com  

## Overview

This reproduction archive accompanies *Bézout Symmetry Breaking and the Exact Diagonally-Scaled Cut-Cone Characterization of All $S_p \times S_q$-Symmetric Lorentzian Matrices* (Version 1.0.2). Building on `doi:10.5281/zenodo.25404542`, it provides a self-contained, fully explicit proof of the unconditional equivalence $M_{p,q}(a,b,c) \in \mathcal{L}\mathrm{or}_{p+q}^+ \iff ab/c^2 \le pq/((p-1)(q-1)) \iff M_{p,q}(a,b,c) \in \mathcal{D}\mathrm{CUT}_{p+q}$ for all $p, q \ge 2$ (including an elementary spectrum proof, a closed-form $p=2$ single-orbit identity, a two-line Universal Cut-Balance Lemma, a three-cut Interior Shift Lemma with an explicit closed-form quadratic shift parameter $\Delta a$, and an explicit $8$-cut $7$-point witness), together with the conditional zonoid-closure equivalence (iv).

## Files (in the extracted top folder)

- `main.pdf` — Compiled manuscript (10 pages, A4, 147021 bytes, SHA-256 `969930e7ec856a38b3e93e73f016c4077cace5fd3481d523abaf23db610eb2da`).
- `main.tex` — LaTeX source.
- `scripts/verify_spsq_dcut.py` — Pure standard-library (`fractions.Fraction`, zero floats) exact rational verifier.
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Detailed record of changes from v1.0.0 to v1.0.2.
- `RUN_RECORD.md` — Deterministic build and exact rational verification record.
- `manifest.json` — Machine-readable file inventory with byte sizes and SHA-256 digests.
- `SHA256SUMS` — SHA-256 checksums for all archive files (excluding `SHA256SUMS` itself).

## Running the Verifier

Run the following commands from the extracted top folder:

```bash
python3 -I -S -B -W error scripts/verify_spsq_dcut.py
python3 -I -S -B -O -W error scripts/verify_spsq_dcut.py
python3 -I -S -B -W error scripts/verify_spsq_dcut.py --negative   # exits with status code 2
sha256sum -c SHA256SUMS
```

## Build Record

- **PDF file:** `main.pdf` (10 pages, A4, 147021 bytes)
- **PDF SHA-256:** `969930e7ec856a38b3e93e73f016c4077cace5fd3481d523abaf23db610eb2da`
- **Compiler:** `pdflatex` (`pdfTeX 3.141592653-2.6-1.40.24`, deterministic 3-pass build x 2 independent clean builds with `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`, byte-identical)
- **Verifier SHA-256:** `043320c20d8e109cca43e8e076b704c713c315bb9796a6385199177a6c4d2586`

Concept record: https://doi.org/10.5281/zenodo.25513011

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25879683
