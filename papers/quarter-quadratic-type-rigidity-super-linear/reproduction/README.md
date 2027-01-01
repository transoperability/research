# Quadratic Type Excess and Fixed-Drop Lifting in Numerical Semigroups

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)
- **Version:** `1.0.3`
- **Concept DOI:** `10.5281/zenodo.25468031`
- **Earlier version (v1.0.0) DOI:** `10.5281/zenodo.25468032`
- **License:** CC-BY-4.0

## Archive Contents

- `quarterquad_1.0.3.pdf` — Compiled manuscript (13 pages, A4, `199273` bytes, SHA-256 `4640c1bad1b34a14d176826efcb3db90bd5e89a7b38c4b6bc2531ac2688a4622`).
- `main.tex` — LaTeX source for the manuscript (SHA-256 `b3f18359d9efda0eb5489681488223dc1cda182b91b786638c548d425a94e0d8`).
- `fig_quarterquad.pdf` — Vector figure (SHA-256 `0f1f0a8b68f9cc0151694d04495bada0796381e5fb99ca51f8eb0caeb235330c`).
- `verify_quarterquad.py` — Standalone zero-floating-point Python verifier over `Q` (SHA-256 `31143c9aa3c3d153793e75c47476ae2949f00acefc1ef7d18e42bf6b07ab1990`).
- `CITATION.cff` — Citation metadata (CFF 1.2.0).
- `CHANGELOG.md` — Summary of revisions from v1.0.2 to v1.0.3 (post-release review).
- `RUN_RECORD.md` — Deterministic build and verification record.
- `README.md` — This file.
- `SHA256SUMS` — SHA-256 checksums for all archive files (excluding `SHA256SUMS` itself).

## Build Parity

From the extracted top folder, `quarterquad_1.0.3.pdf` is reproduced byte-for-byte via three passes of `pdflatex` (`pdfTeX-1.40.24`) with `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, and `TZ=UTC`:

```bash
SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 TZ=UTC pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Run three passes so cross-references and page numbers stabilize; the resulting `main.pdf` is byte-identical to `quarterquad_1.0.3.pdf`.

## Reproducible Verification

Verify archive checksums from the extracted top folder:

```bash
sha256sum -c SHA256SUMS
```

Run the standalone exact rational verifier (standard library only, Python 3.9+):

```bash
python3 -I -S -B -W error verify_quarterquad.py
python3 -O -I -S -B -W error verify_quarterquad.py
python3 -I -S -B -W error verify_quarterquad.py --negative
python3 -I -S -B -W error verify_quarterquad.py --full
```

Default and `-O` modes emit byte-identical JSON with exit code `0`. The `--negative` mode runs five boundary-violation and mutation traps and exits with status `2`. The `--full` mode verifies 85 semigroups (`d = 8..23`, extended `b = 2h - 2`, lifts up to `K = 7`, and all five small-`d` improved witnesses).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25872508
