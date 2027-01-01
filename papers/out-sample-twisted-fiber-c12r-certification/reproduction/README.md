# Twisted-Fiber Morse Lower Bounds on Larger Discrete Tori

- **Version:** 1.0.5
- **Date:** January 2, 2027
- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
- **License:** CC-BY-4.0
- **Concept DOI:** `10.5281/zenodo.25510242`
- **Previous public versions:** `1.0.4` (`10.5281/zenodo.25775497`), `1.0.3` (`10.5281/zenodo.25738447`), `1.0.2` (`10.5281/zenodo.25697938`), `1.0.1` (`10.5281/zenodo.25697581`), `1.0.0` (`10.5281/zenodo.25510243`)
- **Keywords:** 3D mapping torus, C12 fiber, C108 harmonic, C24 harmonic, out-of-sample generalization, certified lower bounds, cubical lower-star Morse, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents

- `c12-out-of-sample-8x3-9x3-1.0.5.pdf` — Compiled A4 manuscript (3 pages, 129169 bytes, SHA-256 `b9739125254247fec40d6283bb1dd9697a2766bee4a1dd1831ea2c386bd3129c`)
- `c12-out-of-sample-8x3-9x3-1.0.5.tex` — Complete LaTeX source (19009 bytes, SHA-256 `ea52410ad5636b4c18ba36211d9718985f107ee4f829a50f770704ce19a0d102`)
- `evidence/verify.py` — Pure-stdlib exact integer verifier (14787 bytes, SHA-256 `5afce0837ffb7c6cdfab70fb82e18961b1cbfc275e900efc9b0a7776e93f00e2`)
- `witnesses/c12_8x3_9x3_1e8_witnesses.json` — 14 refined integer witnesses (147875 bytes, SHA-256 `f62a10fc3f00653ce84cd25f27e2a32cb6118f57a1204840a6fcb1440cda70a5`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction

```bash
sha256sum -c SHA256SUMS && python3 -I -B evidence/verify.py && python3 -I -B -O evidence/verify.py
```

Both modes exit `0` with byte-identical output ending in `OVERALL=PASS`; `--negative` exits `1` and `--bogus` exits `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25875144
