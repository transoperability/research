# Reproduction Archive: Sharpening Independent Domination Bounds: Constants Tending to Two-Thirds for Maximum Degree at Least Six (v1.0.0)

## Contents
- `inddom-bounds-1.0.0.pdf` (116650 bytes, 7 pages, A4, SHA-256 `d2a5e54176afb2ad2e33b2715b9d84cf58ed5798b1bb850e65f057a8139f5e26`)
- `inddom-bounds-1.0.0.tex` (28363 bytes, SHA-256 `5d0fb850e57d37969eeca5fb7adb29c9af26e672045524ec6edf002a5272b4c4`)
- `verify_inddom_bounds.py` (13801 bytes, SHA-256 `c913948330a41bb35ffc26e372d751b96509dbdf6435c4cdbfb41d55d0445a74`) — pure-integer exact verifier (uses only `sys`)
- `RUN_RECORD.md` — compilation and verification record
- `CITATION.cff` — citation metadata
- `CHANGELOG.md` — version history
- `SHA256SUMS` — SHA-256 checksums for all files above

## Verification
Run from the top directory of the unpacked folder with no arguments:

```bash
python3 -I verify_inddom_bounds.py
python3 -I -O verify_inddom_bounds.py
```

Both modes exit with status `0` and produce byte-identical stdout (SHA-256: `dbd9907ddbf46efeb9437d0e325b191ab2db27e470e33d5627cfe72ebe00bec8`). Four negative controls (`--negative 1` through `--negative 4`) exit with status `1`.

Check file integrity with:

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25867475
