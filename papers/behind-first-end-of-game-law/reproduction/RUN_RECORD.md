# Run Record — 1.0.2

Date: 2026-12-26

## Verification Results

1. `python3 -I -S -B -W error independent_check_behind_first.py`
   - Exit status: `0`
   - Stderr: `0` bytes
   - Output token: `SUMMARY failures=0`
   - Dual-mode (`-O`): `0`-byte diff, `0` stderr bytes
2. `python3 -I -S -B -W error independent_check_behind_first.py --negative`
   - Exit status: `1`
   - Caught mutation: `NEGATIVE_CONTROL_CAUGHT: p=3 n=2 R=11 got=47/7 != mutated=48/7`
   - Output token: `SUMMARY failures=1`
3. `python3 -I -S -B -W error independent_check_behind_first.py --bogus`
   - Exit status: `2`
   - Output: `usage: independent_check_behind_first.py [--negative]`
4. `python3 -I -S -B -W error verify_behind_first_law.py` (unchanged from 1.0.1)
   - Exit status: `0`
   - Stderr: `0` bytes
   - Output token: `ALL_THEOREMS=PASS`
   - Digest: `OUTPUT_DIGEST=d0188ab160e79b48`

## Build Information

- Version: `1.0.2` (26 December 2026)
- Typesetting: 3-pass `pdflatex` (`CLEAN_LOG`: zero Overfull/Underfull/undefined/Warning)
- Pages: 8 (A4, `595.276 x 841.89 pts`)
- Concept DOI: `10.5281/zenodo.25634622`
- Previous version (1.0.1): `10.5281/zenodo.25637814`

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25641643
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
