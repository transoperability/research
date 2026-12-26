# Run Record

- **Date:** 2026-12-25 (KST)
- **Release edition:** Version 1.0.1 (reproduction archive)
- **Concept DOI:** https://doi.org/10.5281/zenodo.25541866 (prior v1.0.0: https://doi.org/10.5281/zenodo.25541867)
- **Modulus:** $3^{81} = 443426488243037769948249630619149892803$ ($M_D = 3^{78}$)
- **Verifier:** `verification/verify_mod443426488243037769948249630619149892803_hexacosic.py`
- **Normal mode (`python3 -I -B`):** `rc=0`, `stderr=0 bytes`, `passed=97 failed=0`
- **Optimized mode (`python3 -I -B -O`):** `rc=0`, `stderr=0 bytes`, `passed=97 failed=0`, 0-byte diff vs normal
- **Core mode (`--skip-b`):** `rc=0`, `passed=72 failed=0`
- **Mutation suite (`--negative`):** `rc=1`, `3/3` single-mutation tests caught (`passed=96 failed=1` each)
- **Individual mutations (`--mutate 1`, `--mutate 2`, `--mutate 3`):** each `rc=1`, `passed=96 failed=1`
- **Unknown argument (`--bogus`):** `rc=2` with usage error on stderr
- **AST safety:** imports strictly `fractions` and `sys`; zero floats, zero assertions, zero file I/O
- **Figure generator:** `python3 -I -B paper/generate_fig.py` regenerated `paper/fig1_hexacosic_3p81.pdf` directly from the verification module

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25621786
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
