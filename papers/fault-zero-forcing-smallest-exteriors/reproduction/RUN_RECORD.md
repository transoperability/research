# Run record — version 1.0.3, 16 December 2026

| Step | Result | Last line |
| --- | --- | --- |
| `python3 -I -B verification/verify_witnesses_pure.py` vs `-I -B -O` | PASS | `FZF_PURE_PASS witnesses=12 negative_controls=3 ast=clean` (0-byte diff) |
| `python3 -I -B -O verification/verify.py` | PASS | `ALL PASS` |
| `clang -O3` zero-arg `zk.c`, `fzf.c`, `ext.c`, `ext_sym.c` | PASS | as in `verification/VERIFY.log`, `verification/VERIFY_C5.log` |
| `pdflatex main.tex` (3 passes) | PASS | `Output written on main.pdf (9 pages, 292390 bytes).` (0 errors, 0 overfulls) |
| `sha256sum -c SHA256SUMS` | PASS | `27/27 OK` |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25817876
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 120084 bytes, SHA-256 f57f3c8da65a80143e09cc4aa4d1cd466fc9a1ef45af5d0fc1303987bc1bd8b5. SHA256SUMS lists the deposited bytes.
