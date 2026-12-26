# Order-by-Interference Breakdown, Lower Variational Energy, and Extensive Saturation-Line Degeneracy on the Kagome Lattice (Version 1.0.1)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID: `0009-0007-6512-3326`)
- **Links:** [https://www.transoperability.com/](https://www.transoperability.com/) | [https://www.transoperability.org/](https://www.transoperability.org/)
- **Concept DOI:** `10.5281/zenodo.25579682`
- **Previous version:** `10.5281/zenodo.25579683` (v1.0.0)

## Summary
Version 1.0.1 resolves the general-`k` saturation-line formula, adds explicit model definitions and proofs, clarifies the weighted dimer-covering eigenstates, and adds `--negative` rejection to the independent checker:
- General-`k` saturation line: `mu^(k) = (k/2)J_perp - Gamma^2/(2k J_perp)`, `E_0^(k) = -N Gamma^2/(6k J_perp)` (recovering `k=2` kagome and `k=3` triangular `mu=4/3` at `Gamma=1`).
- Explicit definitions of `H_1 = Gamma A + B`, `G`, and the saturation-line no-adjacent-down manifold; cancellation-impossibility proof for `A-B` exchange leakage across all `Gamma`.
- Clarified `2h_t` spectrum `{-1,-1,+1,+1,+1,+5}` with `a_i = x_i + y_i`, `b_i = x_i - y_i`, and `24` environments on `2x2`.
- Weighted product eigenstates `Psi_D = bigotimes_{i in D} (|up> + r|down>) bigotimes_{i notin D} |up>` on `L_x, L_y >= 2` clusters with honeycomb dimer-covering bijection proof.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_kagome_interference_lines.py
python3 -I -S -B -W error verification/verify_kagome_interference_lines_second.py
python3 -I -S -B -W error verification/check_independent_kagome_interference_lines.py
python3 -I -S -B -W error verification/check_independent_kagome_interference_lines.py --negative
gcc -std=c99 -O2 -Wall -Wextra -Werror verification/replay_kagome_interference.c -o /tmp/replay_kagome && /tmp/replay_kagome
```

Concept DOI: https://doi.org/10.5281/zenodo.25579682

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25610466
