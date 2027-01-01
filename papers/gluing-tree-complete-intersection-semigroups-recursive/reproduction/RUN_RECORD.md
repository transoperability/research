# Run Record — Version 1.0.3 (post-release review revision)

- **Manuscript:** *Box-Cap Frobenius Windows on Glued Complete-Intersection Numerical Semigroups*
- **Concept DOI:** `10.5281/zenodo.25446690` (previous v1.0.2 DOI: `10.5281/zenodo.25870431`; v1.0.1 DOI: `10.5281/zenodo.25846095`; v1.0.0 DOI: `10.5281/zenodo.25446691`)
- **Candidate build engine:** `pdflatex` (`pdfTeX-1.40.24`, 3-pass deterministic build with `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, `TZ=UTC`, verified bit-identical across two independent clean builds, zero warnings, zero overfull boxes)
- **Candidate build scope:** Pre-deposit candidate PDF (`7` pages A4, `145527` bytes, SHA-256 `f2cf0f896518a24ad0ba846bf0becfa4871ef14c0b2785389acfcd2cbad5d042`); any downstream DOI-stamped deposit build is recorded by the publisher at deposit time.
- **Verifier checks:**
  - `python3 -I -S -B -W error verify_gluetree_frob.py` -> exit `0` (all 5 suites passed, including the 6-case extended balanced $s = 4$ sample in Suite 3; zero warnings, zero floats, zero `assert` statements)
  - `python3 -I -S -B -O -W error verify_gluetree_frob.py` -> exit `0` (byte-identical output under `-O`)
  - `python3 -I -S -B -W error verify_gluetree_frob.py --negative` -> exit `2` (falsified realization caught)
  - `python3 -I -S -B -W error verify_gluetree_frob.py --bogus` -> exit `2` (fail-closed CLI)

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25876023
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file gluetree_frob_boundary_1.0.3.pdf was typeset again with its DOI: 145527 bytes, SHA-256 f2cf0f896518a24ad0ba846bf0becfa4871ef14c0b2785389acfcd2cbad5d042. SHA256SUMS lists the deposited bytes.
