# Build and Verification Record (v1.0.1)

- Manuscript PDF: `cyclotomic_clifford_nilpotency_1.0.1.pdf`
- Build tool: `pdflatex` (3-pass deterministic build, `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`; two independent clean builds matched byte-for-byte with 0 overfull hboxes and 0 undefined references)
- Page count: `7` (A4, `595.276 x 841.89 pts` via `pdfinfo`)
- PDF byte size: `466052`
- PDF SHA-256: `9e1b687ed6896edca6a9cb820db7397e2a99c898f80d7e3701b1ab7e543e6d32`
- `main.tex` SHA-256: `3fec0b0e3ed0e248a50a4e82424958ec41a192ee882629d6480887219146acca`
- Verifier: `verify_cheng_wang_wu_2612_49147_cyclotomic_clifford.py` (SHA-256 `d79fc9ff1abb70d4408add9a7ebef00cf0ac781c74b2aa62739e0b5b2e1b9513`)
- Verifier modes: `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error` (exit `0`, empty stderr, identical stdout `1092` bytes, SHA-256 `fb76dcb6bd91550f17c4392e06b5c202b98199da4dbff500bb4093589666a70a`)
- Negative controls: `--negative 1..4` exit `1`; invalid CLI flags (`--bogus`) exit `2`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25854377
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file cyclotomic_clifford_nilpotency_1.0.1.pdf was typeset again with its DOI: 143714 bytes, SHA-256 9e1b687ed6896edca6a9cb820db7397e2a99c898f80d7e3701b1ab7e543e6d32. SHA256SUMS lists the deposited bytes.
