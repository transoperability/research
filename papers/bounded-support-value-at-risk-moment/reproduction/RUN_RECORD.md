# Run Record (1.0.0)

- Date: 2026-12-19 KST
- Compile: 3-pass `pdflatex` (A4, 5 pages, OVERFULL=0, UNDERFULL=0, UNDEF=0)
- PDF SHA-256: `e51c328d6e5f49f41184f8f74d849d3f82a1f83b8e9c584ac59c2a63a4522ad2`
- Verifier replay (`python3 -I -B verification/verify_release.py` and `-O`): `RELEASE_REPLAY_PASS var_upper=7 var_lower=5 spread=9 table1=7 pos_ctrl=6 neg_ctrl=6` (`DUAL_MODE_DIFF=0`)
- Text hygiene: zero internal labels (`EXTERNAL`, `HOLD`, `private`, `-rc`, `5-ZERO`) in `paper/main.pdf`; exact verbatim two-sentence `Use of AI tools` wording verified.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25396477
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
