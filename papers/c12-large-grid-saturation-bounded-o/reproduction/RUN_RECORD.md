# Run Record

- **Package:** `c12-large-grid-witnesses-1.0.5`
- **Date:** 2026-12-26
- **Version:** 1.0.5 (revision following post-release review of `1.0.4`, `doi:10.5281/zenodo.25635402`; earlier `1.0.3`, `doi:10.5281/zenodo.25616638`; `1.0.2`, `doi:10.5281/zenodo.25543401`; `1.0.1`, `doi:10.5281/zenodo.25504569`; concept record `doi:10.5281/zenodo.25397669`)
- **Commands executed in this build:**
  - `python3 -I -S -B -W error verify.py --bogus` (exit `2`, `FAIL: unexpected arguments ['--bogus']`)
  - `python3 -I -S -B -W error verify.py --negative` (exit `0`, `NEGATIVE_CONTROL_MUTATION=REJECTED`)
  - `python3 -I -S -B -O -W error verify.py --negative` (exit `0`, `NEGATIVE_CONTROL_MUTATION=REJECTED`)
  - `verify.self_audit_ast('verify.py')` (`(True, [])`)
  - Three-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (A4, 3 pages, 447773 bytes, 0 errors, 0 overfull/underfull boxes, 0 undefined references; one `h`→`ht` float specifier note)
  - Dynamic pre-Abstract page-1 header gate via `pdftotext -f 1 -l 1` (10 lines, all required tokens `count==1`, all forbidden tokens `count==0`)
- **Full 35-witness replay status:** Not re-executed in this delta packaging turn (~215 s runtime); the core Laplacian, inertia, Davis--Kahan, cubical lower-star link, and cellular boundary routines in `verify.py` and the witness data `c12_large_grid_witnesses.json` are unchanged from `1.0.4` (where `C12_LARGE_GRID_PASS total=35 untwisted=[4, 4, 4] half_twist=[5, 2, 2] point_inv=[6, 5, 3] hom_64=(287, 287) neg_ctrl=True counts_match=True` passed).
- **File hashes:**
  - `main.pdf`: `447773` bytes, SHA-256 `c7b9de1c2571d5da7564bc29913c1470cf30371f49b98b9abe2c8ad9b6490449`
  - `c12_large_grid_witnesses.json`: `153,768` bytes, SHA-256 `e722816e4478233faa1f913d1a9105c9a708f76ba81cf7494167160b544003be`
  - `verify.py`: SHA-256 `41e9097383c30461ed57d65edd9bb4082995ec3ec7fee0ffb5398c0d74edaf95`
- **Scope note:** `verify.py` certifies the 35 listed witnesses and top-degree homology ranks on `(6,4) x C12` (untwisted and half-twist are Q-perfect; point-inversion `sigma` is F2-perfect only). It does not compute an upper-bound certificate over unrecorded modes.

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25640109
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
