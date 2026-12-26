# SELF-24763403-H112 (1.0.0)

**Title:** Exact Minimum Edge Count $e_{\min}(3)=16$ and Non-Monotone Base-Order Collapse for Uniform Blow-Up Defect Ratios of $C_4$-Free Graphs

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

## Main Results
1. **Theorem 1 (`thm:emin`)**: Exact global minimum edge count $e_{\min}(3)=16$ over all base orders $n\ge 14$ for non-monotone connected $C_4$-free graphs with $k\in\{1,3\}^V$ (and $e(G)\ge 18$ whenever the inflated support $A$ is independent).
2. **Theorem 2 (`thm:collapse`)**: Explicit connected $C_4$-free witnesses establishing $n_{\min}(4)\le 12$ ($G_{12}^{(4)}$, $14$ edges), $n_{\min}(5)\le 11$ ($G_{11}^{(5)}$, $11$ edges, symmetric $R(2)=R(4)=68/35$), and $n_{\min}(10)\le 9$ ($T_9^{(10)}$, an $8$-edge tree).
3. **Theorem 3 (`thm:unimodal`)**: Exact shifted forward-difference polynomial positivity certificates proving global strict U-shaped unimodality on $\mathbb{Z}_{\ge 2}$ for all three witnesses.

## Contents
- `main.tex`: LaTeX source (3 pp. A4).
- `main.pdf`: Compiled PDF.
- `verify_h112.py`: Standalone pure-integer/rational Python verifier (zero assertion statements, zero `float` calls).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 digests of the 5 packaged files above.

## Reproduction
```bash
python3 -I -S -B verify_h112.py
python3 -I -B -O verify_h112.py
```
Both commands return byte-identical output and exit code `0`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25445330
