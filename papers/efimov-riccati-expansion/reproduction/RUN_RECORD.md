# Run Record

Version: 1.0.2
Environment: Python 3.11.2 (stdlib only for replay and extensions scripts).
Context: Verification run for v1.0.2 following post-release review.

## Results
- `python3 -I -B efimov_riccati_replay.py`: exit 0, 8/8 gates PASS.
- `python3 -I -B -O efimov_riccati_replay.py`: exit 0, stdout byte-identical to `-I -B`.
- `python3 -I -B efimov_riccati_replay.py --negative`: exit 1 (negative control rejected).
- `python3 -I -B efimov_riccati_extensions.py`: exit 0, 16/16 gates PASS.
- `python3 -I -B -O efimov_riccati_extensions.py`: exit 0, stdout byte-identical to `-I -B`.
- `python3 -I -B efimov_riccati_extensions.py --negative`: exit 1 (negative control rejected).
- `python3 -I -B check_independent_efimov.py`: exit 0, 23/23 checks PASS.
- `python3 -I -B -O check_independent_efimov.py`: exit 0, stdout byte-identical to `-I -B`.
- `python3 -I -B check_independent_efimov.py --mutate 1`: exit 1.
- `python3 -I -B check_independent_efimov.py --mutate 2`: exit 1.
- `python3 -I -B check_independent_efimov.py --mutate 3`: exit 1.
- AST audit: `efimov_riccati_replay.py` and `efimov_riccati_extensions.py` have 0 floats, 0 asserts, no `cmath`, no `__import__`. `check_independent_efimov.py` (unchanged independent numerical/rational cross-checker from v1.0.1) has 0 asserts, no `cmath`, no `__import__`, and 40 float constants.
- `EfimovRiccati.lean`: unchanged from v1.0.1; no Lean 4 compiler present on the packaging host.

## Release build

- Version: 1.0.2 (Concept DOI: https://doi.org/10.5281/zenodo.25586955)
- Previous versions: v1.0.1 (https://doi.org/10.5281/zenodo.25590839), v1.0.0 (https://doi.org/10.5281/zenodo.25586956)
- Typeset with 3-pass `pdflatex` (clean build; 0 errors, 0 warnings, 0 overfull/underfull boxes).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25607260
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
