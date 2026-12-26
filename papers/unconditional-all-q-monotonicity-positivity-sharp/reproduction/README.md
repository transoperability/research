# Unconditional All-q Monotonicity, Positivity, and Sharp Gap for Renyi-2 Multi-Entropy

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**ORCID:** https://orcid.org/0009-0007-6512-3326  

## Overview

This package contains the manuscript (`paper.tex`, `paper.pdf`, Version 1.0.4) presenting an independent proof of the $n = 2$, all-$q$ Rényi-2 multi-entropy monotonicity and positivity statements on $\Pi(q)$ extending the $q = 3$ result studied by Penington, Walter, and Witteveen (JHEP 05 (2023) 008) and proved by Liu, Zhang, Ohyama, Kusuki, and Ryu (Phys. Rev. B 112, 125160, 2025; for $n \ge 3, q \ge 4$ the conjecture is false by Jansma, arXiv:2612.25622v1, while $q = 3, n \ge 3$ is not settled by that construction (Eriksson claims monotonicity there and failure of strict positivity for $3 \le n \le 9$; not audited here)). An earlier public record by Eriksson (AIRR.SCIENCE ARR-2026-1BE1YEH6BD84FS4Q, v1, December 17, 2026) claims the same $n = 2$, all-$q$ statements; priority for those statements should be assessed against that record, and Gadde, Jain, and Kulkarni (SciPost Phys. 20, 086, 2026, arXiv:2406.17447) is cited for attribution.

Specifically, for every integer $q \ge 3$, every finite-dimensional Hilbert space $\mathcal{H}_1 \otimes \cdots \otimes \mathcal{H}_q$, and every nonzero pure state $|\psi\rangle$, merging any two parties $C$ and $D$ reduces the coarse- and fine-grained replica contractions to $\operatorname{Tr}(B)$ and $\operatorname{Tr}(B^2)$ for a positive semidefinite Gram matrix $B = M^\dagger M \succeq 0$. This yields:
- Unconditional positivity $Z_2^{(q)} > 0$ for all $q \ge 2$ (the $n = 2$ case of the positivity question left open in Gadde et al., JHEP 02 (2024) 025, Sec. 7).
- Unconditional monotonicity $S_2^{(q-1)} \le S_2^{(q)}$ across all of $\Pi(q)$, with an exact Lagrange $2 \times 2$-minor gap formula.
- Exact equality characterization $\operatorname{rank}(M) = 1$.
- Sharp upper bound $0 \le S_2^{(q)} - S_2^{(q-1)} \le \log \min(d_C, d_D)$, attained by $|0 \cdots 0\rangle \otimes |\Phi^+\rangle_{CD}$.
- The involution marker at $n = 2$ separating $n = 2$ from $n \ge 3$ in this proof.

## Contents

- `paper.tex` / `paper.pdf` — Complete manuscript (6 pages, A4).
- `verification/verify_renyi2_monotonicity.py` — Primary pure-rational $\mathbb{Q}[i]$ Python verifier (zero floats, zero divisions, zero `assert`, `AST_VIOLATIONS=0`).
- `verification/verify_out.txt` — Recorded output of `python3 -I -B verification/verify_renyi2_monotonicity.py` (byte-identical under `-O`).
- `verification/verify_renyi2_independent_audit.py` — Independent pure-rational $\mathbb{Q}[i]$ Python audit script (6/6 PASS, `AST_VIOLATIONS=0`).
- `verification/audit_out.txt` — Recorded output of `python3 -I -B verification/verify_renyi2_independent_audit.py` (byte-identical under `-O`).
- `verification/einsum_crosscheck.py` — Optional NumPy `einsum` script restricted to `q=3` (`q=4` greedy contraction removed so the script terminates in `<1s`).
- `lean/Renyi2MultiEntropy.lean` — Companion 728-line pure-`Init` Lean 4 source formalizing the abstract Gaussian-integer matrix lemmas behind the proof (the replica-contraction bridge is proved in the text, not in Lean; not re-executed in the packaging environment because Lean 4 is not installed there).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducing the Verification

```bash
python3 -I -B verification/verify_renyi2_monotonicity.py
python3 -I -B -O verification/verify_renyi2_monotonicity.py
python3 -I -B verification/verify_renyi2_monotonicity.py --negative
python3 -I -B verification/verify_renyi2_independent_audit.py
python3 -I -B -O verification/verify_renyi2_independent_audit.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25550811 · Previous version (v1.0.2): https://doi.org/10.5281/zenodo.25627056

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627056

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639997
