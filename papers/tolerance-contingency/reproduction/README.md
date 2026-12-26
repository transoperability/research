# Reflexive-Symmetric (Tolerance) Non-Contingency Logic (`SELF-25065147-H6`, v1.0.0)

Companion verification bundle for:

**Henry Chan Jung**, *"Tolerance Non-Contingency Logic: Simple-Graph Rigidity, Universal Brouwerian Interdefinability, and the Five-Way Cluster-Graph Equivalence"*, B2AGI · TRANSOPERABILITY (`SELF-25065147-H6`, Version `1.0.0`).

## Contents

- `tolerance_contingency.tex` — Publication-grade LaTeX manuscript (Paper Style v1.7.1).
- `tolerance_contingency.pdf` — Compiled PDF manuscript.
- `verify_tolerance_contingency.py` — Pure-integer, zero-dependency Python 3 verifier covering:
  - All `66,066` labeled directed Kripke frames for $n \in \{1, 2, 3, 4\}$ (`2 + 16 + 512 + 65,536`);
  - Simple-graph rigidity $Q^{\odot}(n) = 2^{\binom{n}{2}} = 1, 2, 8, 64$ (zero second-stage quotient loss);
  - Universal $\mathsf{B}$ ($\mathsf{KTB}$) interdefinability $\Box^{\odot} p \leftrightarrow (p \land \Delta^{\odot} p)$ and 2-variable Brouwerian non-contingency modus ponens (`66,066 / 66,066`);
  - Five-way $P_3$-free / cluster-graph equivalence (`2, 16, 296, 14,128` frames; Bell numbers $B_n = 1, 2, 5, 15$ for $n \le 4$, extended exhaustively to all `33,792` simple graphs at $n = 5, 6$ with $B_5 = 52$ and $B_6 = 203$, zero mismatches);
  - Exact depth-1 collapse rigidity (`2, 4, 8, 16` = $2^n$ diagonal-only frames);
  - Exact coincidence $\Delta^{\odot} \equiv_{\mathfrak{F}} \Delta$ (`2, 5, 18, 113` frames);
  - Three explicit negative controls (`NC1`–`NC3`).
- `CITATION.cff` — Citation metadata (CFF 1.2.0).
- `LICENSE` — MIT License.
- `SHA256SUMS` — SHA-256 checksums for all 6 payload files.

## Reproducibility

```bash
python3 -I -B verify_tolerance_contingency.py > run_default.txt
python3 -I -B -O verify_tolerance_contingency.py > run_opt.txt
diff -u run_default.txt run_opt.txt
sha256sum -c SHA256SUMS
```

All proofs are established mathematically in `tolerance_contingency.tex` and verified computationally for finite domains via `verify_tolerance_contingency.py`; no Lean 4 formalization is claimed in this release.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25395432
