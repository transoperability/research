# RUN_RECORD — SELF-24902505-H11 (v1.0.0)

- **Date:** 2026-12-17
- **Verifier:** `evidence/verify.py`
  - **AST Audit:** `(0, 0, 0, 0, 0, 0, 0)`
  - **Dual-Mode Execution:** `python3 -I -B evidence/verify.py` vs `python3 -I -B -O evidence/verify.py` -> `0`-byte diff, `ALL_CHECKS_PASSED`
- **Paper Build:** `pdflatex` (3 passes), `CLEAN_LOG` (0 warnings, 0 overfull hboxes), 3 pages visually inspected at 150 DPI.
- **Zero-Leak Scan:** `ZERO_LEAK_HITS=0`
- **Clean-Room Replay:** Unpacked `SELF-24902505-H11-v1.0.0.zip` to `/tmp/h11_cleanroom`, ran `sha256sum -c SHA256SUMS` and `python3 -I -B evidence/verify.py` -> `ALL_CHECKS_PASSED`.

## v1.0.0 Repair Build (2026-12-17)
- `paper/main.pdf`: SHA-256 `f35cf130242cec336a3c6941f62f413a2774c75bcfa380295a038c7f7d189ff0` (325153 B, 3 pp.)
- `paper/main.tex`: SHA-256 `9788ff2dfe7a15df83f2b317d84bd748cde7d118fee91f21e3fb729655d2064a`
- `evidence/verify.py`: SHA-256 `596e5204b2a790fa6dd8c39d9497eae10bfeae19f165f0650662d4239eadc694`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25421687
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
