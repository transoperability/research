# Concentrating relay groups improves availability under uniformly fixed faults

Version 1.1.4 (previous version: `doi:10.5281/zenodo.25561585`; concept DOI: `doi:10.5281/zenodo.25072817`)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, https://www.transoperability.com/, https://www.transoperability.org/, ORCID `0009-0007-6512-3326`)

## Reproduction

Verify checksums and run all three read-only standard-library verifiers from the unpacked archive root:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_relay_blocks.py
python3 -I -O verification/verify_relay_blocks.py
python3 -I -B verification/verify_relay_blocks.py --negative-check
python3 -I -B verification/verify_run_length.py
python3 -I -O verification/verify_run_length.py
python3 -I -B verification/verify_run_length.py --negative-check
python3 -I -B verification/verify_table1_tv.py
python3 -I -O verification/verify_table1_tv.py
python3 -I -B verification/verify_table1_tv.py --negative-check
```

Expected normal outputs end with `RELAY_BLOCKS_PASS`, `RUN_LENGTH_PASS`, and `TABLE1_TV_EXACT_PASS rows=5/5`. Each `--negative-check` exits with code `1`; unrecognized CLI flags exit with code `2`.

## Files

- `paper.pdf` — compiled manuscript (Version 1.1.4)
- `paper.tex` — LaTeX source
- `verification/verify_relay_blocks.py` — read-only exact verifier (Python stdlib only)
- `verification/verify_run_length.py` — exact initial run-length verifier and negative control
- `verification/verify_table1_tv.py` — exact rational Table 1 verifier and negative control
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

Previous paper and reproduction archive (v1.1.3): https://doi.org/10.5281/zenodo.25561585
Concept DOI (all versions): https://doi.org/10.5281/zenodo.25072817

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25605030
