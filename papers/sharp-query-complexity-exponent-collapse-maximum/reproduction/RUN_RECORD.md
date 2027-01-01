# Build and Verification Record (v1.0.3)

- Authoritative build engine: `pdflatex` (3-pass deterministic build, `TZ=UTC SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1`; two independent runs matched byte-for-byte with 0 overfull hboxes, 0 font warnings, and 0 undefined references)
- Manuscript PDF: `max_influence_exponent_collapse_1.0.3.pdf` (`10 pp.` A4, `595.276 x 841.89` pts, `168389` bytes, SHA-256 `b27650ad6cc0e248afc58c0e65f06886ed24725088c2c1bd61deca83218b2438`)
- LaTeX source: `main.tex` (SHA-256 `a1b3019c1ca7e11e9701b6885cb4ad73d2e288273f87a93676e01e12020ca410`)
- Verifier script: `verify_bao_de_kannan_2612_48966_max_influence.py` (SHA-256 `baa67c08a47552fe91a9819008b0b6ad58ca7b3947a556409e24818e16cc9b3e`, AST `floats=0, asserts=0, truedivs=0, imports=['sys']`)
- Verifier dual-mode replay: `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error` both exit `0` with empty stderr and identical stdout (`1746` bytes, SHA-256 `0417b1a210a6ede5a26158ced442428f9e6464177ca65de95c78892abcc14ac6`)
- Negative controls: `--negative 1..4` exit `1`; invalid CLI `--bogus` and `--negative 9` exit `2`.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25858472
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file max_influence_exponent_collapse_1.0.3.pdf was typeset again with its DOI: 168389 bytes, SHA-256 b27650ad6cc0e248afc58c0e65f06886ed24725088c2c1bd61deca83218b2438. SHA256SUMS lists the deposited bytes.
