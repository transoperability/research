# Run record — version 1.0.4, 23 December 2026

| Step | Result | Last line |
| --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 12/12 OK |
| python3 -I -S -B -W error verification/verify_k15_dependency_v2.py | PASS | `K15_DEP_V2_PASS checks=8 fails=0 pairs=153 cnf_vars=54675 drat_adds=156057 drat_dels=127610 ast=0/0/0/0/0` |
| python3 -I -S -B -O -W error verification/verify_k15_dependency_v2.py | PASS | identical output (diff=0 bytes, empty stderr) |
| verification/verify_k15_v1.py syntax & size | PASS | 10,838 bytes (restored from v1.0.2, `doi:10.5281/zenodo.24978611`) |
| verification/mapping_k15_v1.md size | PASS | 1,112 bytes (restored from v1.0.2, `doi:10.5281/zenodo.24978611`) |
| pdflatex 3-pass deterministic build | PASS | 0 errors |

- Pre-flight repair (1.0.4): main ZIP split from companion CNF/DRAT archive (< 0.4 MB); `verify_k15_v1.py` stripped of `subprocess`/`tempfile`/disk writes and re-checked AST + syntax cleanly.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25613942
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
