# The Sharp Height-3 Phase Transition: Exact All-Height Quadratic Limit 1/2, Breaking the Height-2 Ceiling at d = 8, and Unit-Step All-K Fixed-Drop Lifting

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`)  
**ORCID:** `0009-0007-6512-3326`  
**Version:** `1.0.0` | **DOI:** `10.5281/zenodo.25472343` | **License:** CC-BY-4.0

## Overview

This repository package contains the manuscript, LaTeX source, vector figure, and standalone exact rational/integer verifier proving that height-3 Apery sets already achieve the universal all-height quadratic limit `1/2`, establishing a sharp single-step phase transition from height 2 (`1/3`) to height 3 (`1/2`):

- **Unified Height-3 Reflection-Duality Identity (Lemma 2.1):** Setting `C* = 5m + sigma` (`2*sigma < m`) with constant height 2 on `[sigma, m)` makes every residue in `[sigma, m)` automatically maximal and yields `t(S) - e(S) = |S_lo| + |S_hi| - |X|`.
- **Multiplicity Height-3 Family (Theorem 3.2):** Achieves `t(S) - e(S) = floor((d^2 - 6d + 8) / 2)` for every integer `d >= 6` and `K >= 0`, strictly dominating the height-2 ceiling for every `d >= 8` (`12 > 11` at `d = 8`, `m = 117`; `17 > 16 > 15` at `d = 9`, `m = 183`), beating height-4 by `+1` at every `d >= 7`, and supporting unit-step all-`K` lifting (`m -> m + 1`).
- **Scale-3 Non-Multiplicity Height-3 Family (Theorem 4.3):** Achieves `mu(S) = m - 1 < m` (`m in MinGen(S)`), `d = 2q + 6`, and `t(S) - e(S) = 2q^2 = (d - 6)^2 / 2` for all `q >= 2` and `K >= 0` (strictly beating height-2 for all even `d >= 24`, with unit-step lifting).
- **Sharp Height-3 Phase Transition (Corollary 4.4):** Locks `lim T_max^(1)(d)/d^2 = 0`, `lim T_max^(2)(d)/d^2 = 1/3`, and `lim T_max^(h)(d)/d^2 = 1/2` for every `h >= 3` across all four multiplicity/minimal-generator regimes.

## Verification

Run the standalone zero-floating-point Python verifier (`fractions.Fraction` and `sys` only):

```bash
python3 -I -S -B verify_height3half.py
python3 -O -I -S -B verify_height3half.py
python3 -I -S -B verify_height3half.py --full
python3 -I -S -B verify_height3half.py --negative   # exits with code 2 (4/4 traps caught)
```

Verify file integrity:

```bash
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25472343
