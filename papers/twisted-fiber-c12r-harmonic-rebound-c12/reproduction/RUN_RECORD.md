# Run Record (v1.0.4)

- Date: 2027-01-02
- Verifier: `evidence/verify.py` (dual-mode `python3 -I -S -B -W error` and `-O`)
- `WITNESS_SHA16`: `847fbace45a1d032`
- Dual-mode stdout bytes: `3065` (0-byte diff between normal and `-O`)
- Dual-mode stdout SHA-256: `a9d8b9355c9463fc4176c534ff26c3077c8bbde4b16ce02c9223f0914c85010b`
- Exit codes: normal=`0`, `-O`=`0`, `--negative`=`1`, `--bogus`=`2`
- Result: `AST_SELF_AUDIT=PASS`, `NEGATIVE_CONTROLS=PASS`, `LOWER_BOUNDS_COUNT=PASS`, `OVERALL=PASS`
- Typesetting: 3-pass `pdflatex`, exit `0`, zero errors, zero warnings, zero overfull/underfull boxes; `3` pages A4 (`595.276 x 841.89 pts`).

## Verified File Hashes (excluding `RUN_RECORD.md` and `SHA256SUMS`)

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `c12-twisted-fiber-1e8-1.0.4.pdf` | 135290 | `9a9e91c983acb1dd8026d9cca46f137b5def1d33f16f10a08468db2f87122b8b` |
| `c12-twisted-fiber-1e8-1.0.4.tex` | 19991 | `17827f53cdc5debd507b5cad2d13dffb78531d48566bfa5853eb62e3dadf420f` |
| `evidence/verify.py` | 14869 | `38879712c24ddd5fa88d087f9992c6e36d06bfbea53c32e08f57b326ca405508` |
| `witnesses/c12_twisted_fiber_1e8_witnesses.json` | 243900 | `847fbace45a1d0324409c491fa5fa7f70a4837f602f77ad123fdb237bf4dc852` |
| `README.md` | 2397 | `814b44e0d8dfede24c8c272a59ce3b7d59a5e53b34555e3639be6d1a9ce745ba` |
| `CITATION.cff` | 1329 | `1e93f69d8e2ddeba8769e24cf8ddf5fd4668d6069d17a5598ea3fb4eb12f399b` |
| `CHANGELOG.md` | 6599 | `a8dcba784e841ac18b9127fde827a14fc771dddf782ac0d578786738e0a223a4` |

## Prior Deposited Version Reference (v1.0.3)

- Zenodo `10.5281/zenodo.25774700` (deposited archive `ca5b63165e413b6693ea8ff5ec23728f91be36c4a87e721aae107d26916940ca`):
  - Deposited `c12-twisted-fiber-1e8-1.0.3.pdf`: `133454` bytes, SHA-256 `7bef03bebf17d58b7f2586c41317fd04d9dfb953dea0b7beb437a368242af256`
  - Deposited `c12-twisted-fiber-1e8-1.0.3.tex`: `18935` bytes, SHA-256 `adf5747ab49fed53ddc2848d0f41851f7ab8944775fcc0798e7f62f69ee876f8`

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25872774
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file c12-twisted-fiber-1e8-1.0.4.pdf was typeset again with its DOI: 135290 bytes, SHA-256 9a9e91c983acb1dd8026d9cca46f137b5def1d33f16f10a08468db2f87122b8b. SHA256SUMS lists the deposited bytes.
