# RUN_RECORD (`1.0.1`)

- **Version**: `1.0.1`
- **Date**: 2027-01-01
- **Concept DOI**: `10.5281/zenodo.25290556`
- **Companion Concept DOI**: `10.5281/zenodo.24961794` (`doi:10.5281/zenodo.24961795`)
- **Dual-Mode Replay**:
  - `python3 -I -B verification/verify_release.py` -> `RELEASE_REPLAY_PASS sym_upper=7 sym_lower=7 pos_ctrl=10 neg_ctrl=3`
  - `python3 -I -B -O verification/verify_release.py` -> `RELEASE_REPLAY_PASS sym_upper=7 sym_lower=7 pos_ctrl=10 neg_ctrl=3`
  - Unknown argument check: `python3 -I -B verification/verify_release.py --bogus` -> exit `2`
- **LaTeX Build**: 2-pass `pdflatex` (A4, clean log, zero overfulls, zero undefined references, zero warnings).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25857083
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 98943 bytes, SHA-256 06f68ff52592acafd9f4bbe72173935f6fe28f06771d9cb616bf1bd5f9364417. SHA256SUMS lists the deposited bytes.
