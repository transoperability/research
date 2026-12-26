# Run Record — Version 1.0.3

Date: 2026-12-26
Concept record: `doi:10.5281/zenodo.25317789`
Previous public versions: 1.0.2 (`doi:10.5281/zenodo.25633348`), 1.0.1 (`doi:10.5281/zenodo.25617837`), 1.0.0 (`doi:10.5281/zenodo.25317790`)

## Verification

`evidence/verify.py` is byte-identical to version 1.0.2 (`a3470331e5f488423bc09f3519aa857528ddf9aaefbb3db9b392be7493f839af`).

- `--negative`: exits with code `1` (`NEGATIVE_CONTROL_CAUGHT: q3 constant term -5 -> -6 rejected`, stderr 0 bytes).
- `--bogus`: exits with code `2` (`usage: verify.py [--negative]`, stderr 0 bytes).
- Full dual-mode replay (`-I -S -B -W error` vs `-O`): carried forward from unchanged 1.0.2 `evidence/verify.py` (`ALL_CHECKS_PASSED`, byte-identical stdout, stderr 0 bytes, exit 0).

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25638575
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
