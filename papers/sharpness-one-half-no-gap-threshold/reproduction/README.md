# Reproduction Archive: Sharpness of the One-Half No-Gap Threshold on Maximal Abelian Graph Covers (v1.0.0)

## Contents
- `abelian-gaps-1.0.0.pdf` (106244 bytes, 6 pages, A4, SHA-256 `cff3a7c79d9fa02af5d6033e38fcd2b77dd97826b52d6a22f43f2a066a5f7a0d`)
- `abelian-gaps-1.0.0.tex` (24554 bytes, SHA-256 `639f0556d2ba833a1931091388e6260ad2299dee2aeaa8073fbb3892f059b1a3`)
- `verify_abelian_gaps.py` (6836 bytes, SHA-256 `68e05aefee779f3ee6c0c9019f57e6f759ba45d0df8b3479b8d4bfe1af424605`) — pure-integer exact verifier (uses only `sys`)
- `RUN_RECORD.md` — compilation and verification record
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — version history
- `SHA256SUMS` — SHA-256 checksums for all files above

## Verification
Run from the top directory of the unpacked archive with no arguments:

```bash
python3 -I verify_abelian_gaps.py
python3 -I -O verify_abelian_gaps.py
```

Both modes exit with status `0` and produce byte-identical stdout (SHA-256: `e2ae9984b79a91ee4a42eeaedff1e5b3f20c78a65c468c62cf8fe6e400a92e73`). Four negative controls (`--negative 1` through `--negative 4`) exit with status `1`.

Check file integrity with:

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25863150
