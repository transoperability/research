# Build and Verification Record (Version 1.0.0)

- **Document:** `Jung_2026_alfven-layer-transmission-identities.pdf`
- **Build tool:** `pdflatex` (3 passes, 0 warnings, 0 overfull boxes, 0 underfull boxes)
- **Pages:** 6
- **PDF size:** 357512 bytes
- **PDF SHA-256:** `e2887dfded7d37b4469b7383c815438223bdd1f6073dda893f66359cb2a1570d`

## Verification Results

1. **`verify_alfven_sl2_gates.py`**
   - `python3 -I -S -B -W error verify_alfven_sl2_gates.py`: exit `0`, stderr `0` bytes, `SUMMARY: 16/16 PASS`, `AST_VIOLATIONS=0 RAW_TOKEN_HITS=0`, stdout `SHA-256: 8012ab518a0ea97632b43c155e6415e79fbfc5bf6326608aedc6b3ecd5774a78`.
   - `python3 -O -I -S -B -W error verify_alfven_sl2_gates.py`: byte-identical stdout, exit `0`, stderr `0` bytes.
   - Controls: `--mutate 1`, `2`, `3`, `4` and `--negative` exit `1`; `--bogus` exits `2`.

2. **`check_independent_alfven.py`**
   - `python3 -I -S -B -W error check_independent_alfven.py`: exit `0`, stderr `0` bytes, `SUMMARY: ALL PASS` (11/11 checks, `max |dT| = 9.99e-16`), stdout `SHA-256: 17f0dc97df2d9bd58348fe78ffae274c8d5493e157239f659551beba05f45801`.
   - `python3 -O -I -S -B -W error check_independent_alfven.py`: byte-identical stdout, exit `0`, stderr `0` bytes.
   - Controls: `--mutate 1`, `2`, `3` exit `1`; `--bogus` exits `2`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25622579
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
