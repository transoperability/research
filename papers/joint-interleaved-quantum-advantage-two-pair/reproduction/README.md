# Joint and Interleaved Quantum Advantage for Two-Pair Commutation Decisions (v1.0.2)

Author: Henry Chan Jung  
B2AGI · TRANSOPERABILITY  
ORCID 0009-0007-6512-3326  
www.transoperability.com  
Date: January 2, 2027

## Lineage

- Concept DOI: `10.5281/zenodo.25871180`
- Prior public releases: `1.0.1` (`10.5281/zenodo.25873696`), `1.0.0` (`10.5281/zenodo.25871181`)
- Current package: `1.0.2` (release candidate; no page-1 own-DOI line)

## Contents

- `paper/main.tex` — LaTeX source of the manuscript (A4, `quant-ph; cs.FL`)
- `paper/main.pdf` — Compiled PDF of the manuscript
- `verify_comin_2612_50285_causal_switch.py` — Pure Python 3 verifier (standard library `sys` only; zero floating-point arithmetic)
- `verify_comin_2612_50285_causal_switch.c` — Strict ISO C99 pure-integer verifier (base-$10^9$ arithmetic)
- `verify_comin_2612_50285_causal_switch.lean` — Pure-`Init` Lean 4 formal certificate skeleton (not compiled in the packaging environment because no Lean 4 toolchain is installed)
- `CITATION.cff` — Citation metadata (`type: article`, `version: "1.0.2"`)
- `CHANGELOG.md` — Version history
- `SHA256SUMS` — SHA-256 checksums for all files in this archive

## Reproduction

From the top-level directory of the unpacked archive:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_comin_2612_50285_causal_switch.py
python3 -I -B -O verify_comin_2612_50285_causal_switch.py
gcc -std=c99 -Wall -Wextra -Werror -pedantic -O2 verify_comin_2612_50285_causal_switch.c -o verify_c99 && ./verify_c99
```

Both Python modes and the compiled C99 verifier produce byte-for-byte identical output ending with `ALL_CHECKS_PASSED=8/8`. Four negative controls (`--negative 1` through `--negative 4`) test corrupted brackets, invalid `AND` bounds, unattainable `AND` targets, and the `1/100000` `OR` interleaving gap.

This release candidate addresses Carlo Comin, *Causal-Switch Quantum Automata and an Exact Parity Law*, `arXiv:2612.50285v1` (`quant-ph; cs.FL`, December 31, 2026).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25877357

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 149385 bytes, SHA-256 b4388e5d8c90c6dda5921bbf66528602fb990e11c84285d58a717c483f233f30. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
