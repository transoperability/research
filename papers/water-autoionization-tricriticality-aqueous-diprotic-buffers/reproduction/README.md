# Water-Autoionization Tricriticality in Aqueous Diprotic Buffers (Version 1.0.2)

**Author:** Henry Chan Jung ([ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326), [b2agi.com](https://b2agi.com), [www.transoperability.com](https://www.transoperability.com), [www.transoperability.org](https://www.transoperability.org))
**Concept DOI:** `10.5281/zenodo.25640402`
**Supersedes:** Version 1.0.1 (`10.5281/zenodo.25644859`) and Version 1.0.0 (`10.5281/zenodo.25640403`)
**Baseline Study:** `10.5281/zenodo.25141035` (Version 1.0.0: `10.5281/zenodo.25141036`)
**License:** CC-BY-4.0

## Archive Contents

- `water-autoionization-tricriticality-1.0.2.pdf`: Typeset manuscript (byte-identical to the standalone release PDF).
- `main.tex`: LaTeX source for deterministic `pdflatex` compilation.
- `verify_water_tricritical.py`: Standalone pure-rational (`fractions.Fraction`) verifier (4 gates, 478 checks).
- `expected.txt`: Expected stdout from `verify_water_tricritical.py`.
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Version history from v1.0.0 to v1.0.2.
- `RUN_RECORD.txt`: Verification command log and check summary.
- `manifest.json`: File inventory with exact byte sizes and SHA-256 checksums.
- `SHA256SUMS.txt`: SHA-256 verification sums for all archive files.

## Verification

Run the exact rational verifier under both standard and optimized Python modes:

```bash
python3 -I -S -B -W error verify_water_tricritical.py > out_std.txt
python3 -I -S -B -O -W error verify_water_tricritical.py > out_opt.txt
cmp -s out_std.txt out_opt.txt && cmp -s out_std.txt expected.txt && echo "OK"
```

Negative and invalid-flag controls (both must exit with status `2`):

```bash
python3 -I -S -B -W error verify_water_tricritical.py --negative
python3 -I -S -B -W error verify_water_tricritical.py --bogus
```

Verify archive checksums:

```bash
sha256sum -c SHA256SUMS.txt
```

## Formalization Disclosure

All algebraic identities, perfect-square certificates, and phase-boundary witnesses in this archive are certified in exact pure-rational Python arithmetic; no Lean 4 formalization archive is included.

## Use of AI Tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25646001
