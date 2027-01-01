# Build and Verification Record

- **Version:** 1.0.2 (January 1, 2027) — revision candidate; concept DOI `10.5281/zenodo.25835415`; previous public versions: 1.0.1 (`10.5281/zenodo.25842735`), 1.0.0 (`10.5281/zenodo.25835416`).
- **LaTeX build:** 3-pass `pdflatex` (`SOURCE_DATE_EPOCH=1700000000`), A4, 4 pages, 0 errors, 0 warnings, 0 overfull boxes, 0 underfull boxes.
- **Packaged PDF:** `nonbinary-half-singleton-lengths-1.0.2.pdf` (108272 bytes, 4 pp. A4, SHA-256 `457da137783a962b34e480667e925f7eae105c0e31fce4acd85963dc034ee37c`).
- **Packaged TeX:** `nonbinary-half-singleton-lengths-1.0.2.tex` (21031 bytes, SHA-256 `0d09fe794c9623f5fc04ad60b5f6c31090540a457775c202a15f3cb0d555a71d`).
- **Verifier:** `verify_nonbinary_half_singleton.py` (26514 bytes, SHA-256 `8cb76458e4b4d6b2cd85f0a117212053781dd6400c48910652d26c3afe7b5106`).
  - AST imports: `['sys']`.
  - Dual-mode `python3 -I -S -B -W error` and `-O`: exit 0/0, stderr 0/0 B, 0-byte diff, stdout 1320 B, SHA-256 `b8821d7ea52ca9ec50bd6b7efcd98881f29486a6466f786082cd7217c20049aa`.
  - Negative controls: `--negative 1..4` exit 1,1,1,1; `--negative 0`, `--negative 5`, `--bogus` exit 2,2,2.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25865402
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file nonbinary-half-singleton-lengths-1.0.2.pdf was typeset again with its DOI: 108272 bytes, SHA-256 457da137783a962b34e480667e925f7eae105c0e31fce4acd85963dc034ee37c. SHA256SUMS lists the deposited bytes.
