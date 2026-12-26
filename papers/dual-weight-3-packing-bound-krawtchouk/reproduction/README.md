# The Dual Weight-3 Packing Bound, Krawtchouk Linear Obstructions, and Purely Algebraic Extremal Ceilings for Linear Boolean Networks Through Order Twelve

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Websites:** https://b2agi.com/ · https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.2 (December 26, 2026)
- **Concept DOI:** https://doi.org/10.5281/zenodo.25640374
- **Supersedes:** v1.0.1 (https://doi.org/10.5281/zenodo.25645206), v1.0.0 (https://doi.org/10.5281/zenodo.25640375)
- **License:** CC BY 4.0

## Archive Contents

- `krawtchouk-packing-boolean-networks-1.0.2.pdf` — Compiled manuscript (8 pages, A4, `pdfTeX-1.40.24`, 444092 bytes, SHA-256 `1eb52a1fd928197cbe7e8e974dff6aa9eee690112b5d73f4b74245ff27d8607d`).
- `paper/main.tex` — Complete LaTeX source for the manuscript.
- `verification/verify_krawtchouk_packing.py` — Standalone pure-integer Python verifier (zero-float, zero-division, zero-OS/file I/O, zero-`assert`).
- `verification/out_normal.json` — Reference verifier output (5093 bytes, SHA-256 `af465ddd4d00d8c412628d89e6a7957a5d7ad8522b44ef04aa34d759474d8fdb`).
- `CITATION.cff` — Machine-readable citation metadata.
- `REPRODUCE.md` — Exact deterministic build and verification commands.
- `CHANGELOG.md` — Version history from v1.0.0 through v1.0.2.
- `RUN_RECORD.txt` — Recorded build environment, tool versions, and verification summary.
- `manifest.json` — Machine-readable file inventory with exact byte sizes and SHA-256 digests.
- `SHA256SUMS.txt` — SHA-256 checksums for all archived files.

## Quick Verification

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verification/verify_krawtchouk_packing.py | diff -u verification/out_normal.json -
python3 -I -S -B -O -W error verification/verify_krawtchouk_packing.py | diff -u verification/out_normal.json -
python3 -I -S -B -W error verification/verify_krawtchouk_packing.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25647507
