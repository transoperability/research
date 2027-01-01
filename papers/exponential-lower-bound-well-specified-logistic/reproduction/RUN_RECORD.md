# Build and Verification Record

- **Version:** 1.0.3 (January 1, 2027) — revision candidate; concept DOI `10.5281/zenodo.25826154`; previous public versions: 1.0.0 (`10.5281/zenodo.25826155`), 1.0.1 (`10.5281/zenodo.25832159`), 1.0.2 (`10.5281/zenodo.25838207`).
- **LaTeX build:** 3-pass `pdflatex` (`SOURCE_DATE_EPOCH=1700000000`), A4, 8 pages, 0 errors, 0 warnings, 0 overfull boxes, 0 underfull boxes.
- **Packaged PDF:** `paper/main.pdf` (146078 bytes, 8 pp. A4, SHA-256 `ebfdcbd63b05402956fec512c34ca8f542156a3a4227c4bd1b00948c31d5d07f`).
- **Packaged TeX:** `paper/main.tex` (36188 bytes, SHA-256 `c641fe1a584ad4ed5eb27ca1fd7f4f53a17d2ca04402e9bbc6b292ea1b3e05db`).
- **Verifier:** `verify_logistic_erasures.py` (14223 bytes, SHA-256 `fe50de92ffbff6dfd4fb997481edae0f08ed05c7eb0b9ec40b2240d7d2907e12`, unchanged).
  - `python3 -I -S -B -W error verify_logistic_erasures.py`: exit 0, stdout 2016 B, stderr 0 B, `PASS_ALL=1`.
  - `python3 -I -S -B -O -W error verify_logistic_erasures.py`: exit 0, stdout 2016 B, stderr 0 B, 0-byte diff.
  - stdout SHA-256: `cb9ba696796491e253e53d85df5a5a5406903e060cd3ba4eb496268e7a050719`.
  - `--negative 1..4`: exit 1, 1, 1, 1.
  - `--negative 99`, `--negative x`, `--bogus`: exit 2, 1, 2.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25864651
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 146078 bytes, SHA-256 ebfdcbd63b05402956fec512c34ca8f542156a3a4227c4bd1b00948c31d5d07f. SHA256SUMS lists the deposited bytes.
