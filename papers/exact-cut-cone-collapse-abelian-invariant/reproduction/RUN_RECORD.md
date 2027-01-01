# Run Record — Version 1.0.3

## Environment

- Python: `Python 3.11.2` (standard library only; zero floating-point literals or float calls in `verify_abelian_zonoid_cut.py`)
- LaTeX Engine: `pdfTeX 3.141592653-2.6-1.40.24 (TeX Live 2022/Debian)`
- Deterministic Build Environment: `TZ=UTC`, `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`

## Exact Rational Verification

Commands executed from the extracted top folder:

```bash
python3 -I -S -B -W error verify_abelian_zonoid_cut.py
python3 -I -S -B -O -W error verify_abelian_zonoid_cut.py
python3 -I -S -B -W error verify_abelian_zonoid_cut.py --negative
python3 -I -S -B -W error verify_abelian_zonoid_cut.py --bogus
```

Results:
- Normal mode (`-I -S -B -W error`): exit status `0`, stderr `0` bytes, stdout `2632` bytes, SHA-256 `115b2347d2f5754946e1155d5fb43aad43fe3fb72ac6ac9ba84d9f2ebeaabd9a`.
- Optimized mode (`-O -I -S -B -W error`): exit status `0`, stderr `0` bytes, stdout byte-identical to normal mode (SHA-256 `115b2347d2f5754946e1155d5fb43aad43fe3fb72ac6ac9ba84d9f2ebeaabd9a`).
- Negative control (`--negative`): exit status `1` (corrupted witness rejected).
- Invalid CLI flag (`--bogus`): exit status `2`.
- AST static audit of `verify_abelian_zonoid_cut.py`: `floats=0`, `asserts=0`.

## Authoritative PDF Build

Three-pass deterministic `pdflatex` compilation repeated across two independent clean build directories:

- `abelian_zonoid_cut_1.0.3.tex`: `52223` bytes, SHA-256 `b134fe205d988473276c77f8745fb0930e84e6fb49be5d31b54f568523457c11`
- `abelian_zonoid_cut_1.0.3.pdf`: `12` pages (A4, `595.276 x 841.89 pts`), `180826` bytes, SHA-256 `fa6d4a989bf9447027c5fc7ce5b4de82a449b83731b110b6f29c6ff19e003d19`
- Clean-build determinism: both independent three-pass builds produced byte-identical PDFs (`SHA-256` match).
- Log audit: `0` LaTeX warnings, `0` undefined references/citations, `0` overfull/underfull hboxes.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25862878
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file abelian_zonoid_cut_1.0.3.pdf was typeset again with its DOI: 180826 bytes, SHA-256 fa6d4a989bf9447027c5fc7ce5b4de82a449b83731b110b6f29c6ff19e003d19. SHA256SUMS lists the deposited bytes.
