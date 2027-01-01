# Run Record — 1.0.1 (1 January 2027)

- TeX build: `pdflatex` (2 passes) -> 4 pages, A4 (`595.276 x 841.89 pts`), 0 errors, 0 warnings, 0 overfull boxes, 0 undefined references.
- Verifier: `python3 -I -B verification/verify_release.py` (exit 0) and `python3 -O verification/verify_release.py` (exit 0, byte-identical):
  `RELEASE_REPLAY_PASS census=5 bounds=15 pos_ctrl=3 neg_ctrl=3`
- Unknown CLI flag check: `python3 -I -B verification/verify_release.py --bogus` -> exit 2 (`Unknown argument(s): --bogus`).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25856660
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file Jung_2026_n-lens-nesting-bounds.pdf was typeset again with its DOI: 96855 bytes, SHA-256 857e533027b763b959212a3f58fcfe19b1cc4ea4f122a65cfe760c8637d69430. SHA256SUMS lists the deposited bytes.
