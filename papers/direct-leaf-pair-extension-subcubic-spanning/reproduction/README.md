# Direct Leaf-Pair Extension for Subcubic Spanning Trees under Ore's Condition

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**Website:** https://www.transoperability.com  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Version:** 1.0.1 (January 1, 2027; revises v1.0.0, https://doi.org/10.5281/zenodo.25818680)  
**Concept DOI:** https://doi.org/10.5281/zenodo.25818679

## Contents

- `main.tex`: LaTeX source for the A4 manuscript (SHA-256 `c28ee5e12a024df1bdde5d3e3836c46c94f5f62c88a4c9576b0d837f737b6ce6`).
- `main.pdf`: Compiled A4 PDF, 5 pages, 595.276 x 841.89 pts (SHA-256 `efd2104038c0572a01b34b959396b9b8eba1f5501754ec8041062588ec760486`).
- `verify_ore_subcubic_trees.py`: Standalone standard-library pure-integer verifier (`sys` only; zero floats, zero external dependencies, zero `assert` statements, zero file writes; SHA-256 `ef8911bb0c6ab3fc293859d9ba9471db6c3f76d453e7060c219ec62aa0b78bbb`).
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Verifier run record and stdout digest.
- `CHANGELOG.md`: Summary of revisions from v1.0.0 to v1.0.1.
- `SHA256SUMS`: SHA-256 digests of the packaged files.

## Reproducibility

```bash
python3 -I -S -B verify_ore_subcubic_trees.py
python3 -I -B -O verify_ore_subcubic_trees.py
```

Both modes execute every check (no `assert` statements are used) and produce byte-identical output ending with `ALL_CHECKS_PASSED` (exit status `0`, stdout SHA-256 `5327d7cf99e89ab28eca8e39561881f6562497c5075aa37b0c059b6b61007471`). Passing `--negative 1`, `--negative 2`, `--negative 3`, or `--negative 4` exits with status `1` (controls 1, 2, and 4 confirm true premises and reject; control 3 is a corrupted-split mutation on `W_18`). Passing unexpected command-line arguments prints `USAGE_ERROR` and exits with status `2`.

To verify package checksums:

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25860684
