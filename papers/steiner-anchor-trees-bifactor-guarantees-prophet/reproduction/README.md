# Steiner-Anchor Trees and Bifactor Guarantees for Prophet Prize-Collecting TSP

Companion reproduction archive for:

- **Title:** Steiner-Anchor Trees and Bifactor Guarantees for Prophet Prize-Collecting TSP
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com`)
- **Date:** January 1, 2027
- **Version:** 1.0.4
- **Pages:** 9 pages (A4)
- **PDF SHA-256:** `aa5b7b335ebf9d44fb96168efd96ad12ef4dfb13bb4a26e6622136451e374784`
- **Source (`paper/main.tex`) SHA-256:** `b4df8fa64387c67b724b2cfcf6d95c9626e9c80bedb02f233ed1b39da310ba3d`

## Archive Contents

- `paper/steiner-anchor-trees-bifactor-guarantees-prophet-1.0.4.pdf` — compiled A4 manuscript (10 pages; byte-identical to the standalone PDF)
- `paper/main.tex` — LaTeX source
- `verification/verify_prophet_pctsp_steiner_tree_lmp.py` — pure-rational Python verifier (`fractions` and `sys` only; zero floating point)
- `verification/verify_prophet_pctsp_steiner_tree_lmp.c` — integer ISO C99 verifier
- `formal/prophet_pctsp_steiner_tree_lmp.lean` — companion Lean 4.35.0 file containing sixteen algebraic fragments (not compiled in this build environment)
- `CITATION.cff` — citation metadata (previous published versions v1.0.3, v1.0.2, and v1.0.0 recorded under `identifiers:`; v1.0.1 was an unpublished internal revision)
- `CHANGELOG.md` — summary of changes from v1.0.0 to v1.0.4
- `SHA256SUMS` — SHA-256 manifest for all archive files

## Reproducing Verification Results

Run from the top directory of the extracted archive with no arguments:

```bash
python3 -I -B verification/verify_prophet_pctsp_steiner_tree_lmp.py
python3 -I -B -O verification/verify_prophet_pctsp_steiner_tree_lmp.py
```

Both invocations produce identical output and exit with status `0`, verifying all five suites (`T1_TREE_EXHAUSTIVE`, `T2_BROOM_SEPARATION`, `T3_BIFACTOR_LMP`, `T4_VARIATIONAL_SOS`, `T5_DICKMAN_EXACT`, including `a4=3/4`). Out-of-range `--negative` arguments (outside `1..4`) are rejected with a usage error and exit status `1`.

To run the companion ISO C99 verifier:

```bash
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/verify_prophet_pctsp_steiner_tree_lmp.c -o /tmp/verify_pctsp
/tmp/verify_pctsp
```

## AI Tools Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25732932
Previous version (v1.0.3) archive: https://doi.org/10.5281/zenodo.25743781
Previous version (v1.0.2) archive: https://doi.org/10.5281/zenodo.25740783
Previous version (v1.0.0) archive: https://doi.org/10.5281/zenodo.25732933

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25862728

## Final deposited PDF

The deposited file paper/steiner-anchor-trees-bifactor-guarantees-prophet-1.0.4.pdf was typeset again with its version DOI on page 1: 164241 bytes, SHA-256 aa5b7b335ebf9d44fb96168efd96ad12ef4dfb13bb4a26e6622136451e374784. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
