# Symmetric-Kernel (Mutual-Accessibility) Non-Contingency Logic (`SELF-25065147-H8`, v1.0.0)

Companion verification bundle for:

**Henry Chan Jung**, *"Symmetric-Kernel Non-Contingency Logic: Complementary Fiber Duality, Interior Mass Reversal, and Exact Separation of Depth-Collapse Laws"*, B2AGI · TRANSOPERABILITY (`SELF-25065147-H8`, Version `1.0.0`).

## Contents

- `symmetric_kernel_contingency.tex` — Publication-grade LaTeX manuscript (Paper Style v1.7.1).
- `symmetric_kernel_contingency.pdf` — Compiled PDF manuscript.
- `verify_symmetric_kernel_contingency.py` — Pure-integer, zero-dependency Python 3 verifier covering:
  - All `66,066` labeled directed Kripke frames for $n \in \{1, 2, 3, 4\}$ (`2 + 16 + 512 + 65,536`);
  - Exact image isomorphism with symmetric closure (`H5`): $Q^{\cap}(n) = Q^{\leftrightarrow}(n) = 1, 4, 42, 782$ (2nd-stage quotient loss `1, 4, 22, 242`);
  - Exact complementary fiber duality: $|\mathrm{Fib}_{\cap}(S)| = 3^{\binom{n}{2} - |E(S)|}$ vs. $|\mathrm{Fib}_{\leftrightarrow}(S)| = 3^{|E(S)|}$;
  - Interior mass reversal & strict separation of depth-1 triviality (`2, 13, 270, 17,739`), depth-2 triviality (`2, 14, 334, 26,596`), depth-1 collapse (`2, 15, 388, 33,939`), and positive introspection (`2, 16, 458, 44,827`);
  - Universal 2-variable Brouwer-MP (`66,066 / 66,066`) and exact reflexivity characterization of $\Box^{\cap} p \leftrightarrow (p \land \Delta^{\cap} p)$ (`1, 4, 64, 4,096` = $2^{n(n-1)}$ frames);
  - Exact dual coincidence criteria: classical $\Delta$ (`2, 12, 132, 2,350`) and symmetric closure $\Delta^{\leftrightarrow}$ (`2, 10, 76, 1,132`);
  - Three explicit negative controls (`NC1`–`NC3`).
- `CITATION.cff` — Citation metadata (CFF 1.2.0).
- `LICENSE` — MIT License.
- `SHA256SUMS` — SHA-256 checksums for all 6 payload files.

## Reproducibility

```bash
python3 -I -B verify_symmetric_kernel_contingency.py > run_default.txt
python3 -I -B -O verify_symmetric_kernel_contingency.py > run_opt.txt
diff -u run_default.txt run_opt.txt
sha256sum -c SHA256SUMS
```

All proofs are established mathematically in `symmetric_kernel_contingency.tex` and verified computationally for finite domains via `verify_symmetric_kernel_contingency.py`; no Lean 4 formalization is claimed in this release.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25313838
