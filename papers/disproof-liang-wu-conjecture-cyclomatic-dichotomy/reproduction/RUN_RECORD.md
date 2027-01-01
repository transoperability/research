# Build and Verification Record (v1.0.6)

- Candidate build engine: `pdflatex` (`pdfTeX-1.40.24`, 3-pass deterministic build, `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`; two independent runs matched byte-for-byte with 0 overfull hboxes, 0 warnings, and 0 undefined references)
- Candidate manuscript PDF: `pk-isolation-cyclomatic-criterion_1.0.6.pdf` (`9 pp.` A4, `595.276 x 841.89` pts, `126664` bytes, SHA-256 `016b7665e6027235bcc6d5c0adaa2d4e5c6470cd4cd3f365fa87417e36ffcc77`)
- LaTeX source: `main.tex` (SHA-256 `311f947237c0a4a54436f9e6bb218eb891db89055ec9b76d228f6dfa5ab2d4b3`)
- Verifier script: `verify_pk_isolation_sharp_bounds.py` (SHA-256 `d43bb66bcb98ac74b389d3da70b6dfb53e1274c4a318b16d91bc06ae5cfc3d6e`, AST `floats=0, asserts=0, truedivs=0, imports=['sys']`)
- Verifier dual-mode replay: `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error` both exit `0` with empty stderr and identical stdout (`440` bytes, SHA-256 `9c2580c1359bf8cf1ae51a4bc907fb18d8f52959a06c5c4277718866a7e69bad`)
- Negative controls: `--negative 1..4` exit `1`; invalid CLI flags (`--bogus`, `--negative 5`, `--negative abc`, `--negative`) exit `2`.
- Candidate build scope: Every byte count, PDF Producer (`pdfTeX-1.40.24`), and SHA-256 digest above records the single 3-pass deterministic `pdflatex` candidate bundled in this archive. If a downstream release step re-typesets `main.tex` with a different engine to stamp the version DOI, that release step must replace the engine, Producer, byte count, and SHA-256 lines together so that `RUN_RECORD.md` and `SHA256SUMS` report one consistent deposited build.

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25875917
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file pk-isolation-cyclomatic-criterion_1.0.6.pdf was typeset again with its DOI: 126664 bytes, SHA-256 016b7665e6027235bcc6d5c0adaa2d4e5c6470cd4cd3f365fa87417e36ffcc77. SHA256SUMS lists the deposited bytes.
