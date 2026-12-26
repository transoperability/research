# Run Record

- **Version:** `1.0.0` (2026-12-26)
- **Verifier:** `verification/verify.py` (SHA-256 `e81facbdc5134b1fcf08fc5fc5ca790ac8cfff2ee2fce58f28ae53e875c1719f`; standard library only: `ast`, `collections`, `pathlib`; read-only, zero floats, zero assertions, zero `os` imports, zero file writes).
- **Dual-Mode Verification:** `python3 -I -B` vs `python3 -I -B -O` -> `RC1=0`, `RC2=0`, `DIFF=0`, `EDIFF=0`, `stderr=0B`.
- **Verifier Output:**
  `GLOBAL_GAP_BOUND_PASS perms=46232 burnt=4282 max_eps=0,1,1,2,2,3,3 eq2g=0,0,0,1,3,9,21 fail2=0,0,0,1,4,10,21 bdiam=1,4,6,8,10 witnesses=286 neg_ctrl=3 ast=0/0/0/0/0/0/0`
- **Stdout SHA-256:** `87a4b645d46efb45987dd5639ddcc7af694f2d1926927296885d2e3b2da7640e`
- **LaTeX Build:** `pdflatex` (3 passes), `paper/main.pdf`, 5 pages, `318,205` bytes, `overfull=0`, `underfull=0`, `undef=0`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25643851
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
