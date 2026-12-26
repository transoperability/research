# Changelog

## 1.0.2 (2026-12-23)

Post-release review corrections applied to version 1.0.1 (`doi:10.5281/zenodo.25510624`):

- **Abstract and Introduction (Open Problem 2 scope)**: Scoped the exact finite-horizon boundary claim to $s = 2$, stating that $s \ge 2$ receives a constructive sufficient cap while the exact threshold for $s \ge 3$ remains open.
- **Abstract, Introduction, and Theorem 4.1(a) (full-rank scope)**: Scoped $\det(M) \neq 0$ full-rank certification explicitly to the $14$ Fibonacci-chamber instances in Suite 4 and removed the unproved general unit-prefix orbit-matrix construction claim from the proof.
- **Theorem 4.1(b) (revival timing and rank)**: Replaced the claim that extinct chambers revive immediately upon crossing $V_{\mathrm{perm}}(a)$ with the exact realization threshold $V^*(Q) := \min\{V : Q(u_E) \in \mathcal{S}_V(a)\}$ satisfying $V < V^*(Q) \le V_{\mathrm{perm}}(a)$, noting full rank for the two worked examples only.
- **Remark 2.2 (last sentence)**: Corrected the monotonicity statement to note that for $(4, 11)$ the hole count grows up to $V = 8$ and then decreases to $0$ at $V = a_2 = 11$.
- **Table 1, row $(6, 9, 10)$**: Corrected label from *pairwise non-coprime* to *not pairwise coprime* (since $\gcd(9, 10) = 1$).
- **Metadata**: Updated version to `1.0.2`, set placeholder DOI `10.5281/zenodo.25547648`, and explicitly labelled previous public versions `1.0.1` (`25510624`) and `1.0.0` (`25446180`).
- **Unchanged files**: `verify_dualcap_frob.py` and `fig_dualcap_frob.pdf` are byte-identical to version 1.0.1.

## 1.0.1

Post-release review corrections applied to version 1.0.0 (`doi:10.5281/zenodo.25446180`).
