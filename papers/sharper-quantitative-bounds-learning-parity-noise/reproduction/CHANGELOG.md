# Changelog

## 1.0.4 (January 1, 2027)
Post-release review delta from 1.0.3:
- Theorem 2: Explicitly identified `P'_t = Pr[tau = t]` from Lemma 3.7 of `arXiv:2612.49123v1` and added the proof that the improvement factor exceeds `max(1, t*xi)`.
- Table 1 and Theorem 4: Replaced the unqualified `iff` row with the asymptotic Fano ratio `p / p_*(epsilon)` (`N -> infinity`) and added the strict Jensen justification for `D_KL < ln(1 + chi^2)`.
- Theorem 3: Added the sparse-row case (by `(k,d) <-> (d,k)` symmetry of Proposition 7.2) and proved optimality of `16 * alpha_opt * n * s` over general thresholds `ts` (`t > 1`).
- Theorem 1, Theorem 4, References, and Section 3: Added parity scope and `epsilon = 1` proof details, completed the `k < N` rectangle contradiction, added Raz (2016) and Fano (1961), wrote out the `7.23` denominator derivation (and a fortiori `7.3`), and clarified the Lean 4 formalization scope.
- Standardized the `Use of AI tools.` paragraph immediately before References to the canonical two-sentence statement.
- Synchronized `README.md` (including accurate 1.0.2/1.0.3/1.0.4 notes), `RUN_RECORD.txt`, and `SHA256SUMS` with the actual verifier SHA-256 hashes.

## 1.0.3 — January 1, 2027
- Post-release review repair: added the explicit proof of the optimized threshold $(k+r)(d+r) < 16\alpha_{\mathrm{opt}}\,ns \approx 24.477\,ns$ at the end of the proof of Theorem 3 (`thm:rectlimit`), together with the explicit rectangle bound $d' < s\log_2\frac{n}{k'-s}$ used in the second branch.
- Bumped version metadata to `1.0.3` and refreshed `SHA256SUMS`. Verifier scripts are unchanged from `1.0.2`.

## 1.0.2 — January 1, 2027
Revisions following post-release review:
- **Theorem 3 (`thm:rectlimit`) and Table 1**: Restored the source hypothesis $r \ge 4096$ and explicit rectangle-condition hypothesis $(k,d,r)$ required by Lemma 6.16 of arXiv:2612.49123v1 (replacing the overbroad `$r \ge 0$` statement; all dilation algebra, constants, Lean theorems 12--16, and verifier checks are unchanged).
- **Source cross-references and Theorem 2 notation**: Replaced bracketed placeholder labels throughout with the source numbering of arXiv:2612.49123v1 (`Proposition 5.8`, `Lemma 3.7`, `Lemma 6.16(ii)`, `Proposition 7.2`, `Proposition 8.1`), and clarified in Theorem 2 that $\tau$ and $P_j$ follow Lemma 3.7 of the source.
- **Packaging**: Refreshed `paper.pdf`, `README.md`, `CITATION.cff` (`1.0.2`), `RUN_RECORD.txt`, and `SHA256SUMS`. Verifier files (`verify_sherstov_2612_49123_lpn_memory.py`, `.c`, and Lean file) are unchanged from `1.0.1`.

## 1.0.1 — January 1, 2027
Revisions following post-release review:
- **Theorem 4 (`thm:fano`), Abstract, Key idea, and Table 1**: Replaced the unqualified $p > 1/2$ Fano-dominance claim with the exact noise-dependent asymptotic threshold $p_*(\epsilon) = C(\epsilon)\ln 2 / \ln(1+\epsilon^2) \in (1/2, 1)$ ($\lim_{\epsilon\to 0} p_*(\epsilon) = 1/2$), explicitly stated the success-probability hypothesis $p \ge 1/2$ for the $7.3\epsilon^2$ sample lower bound, proved $1/2 < p_*(\epsilon) < 1$ via $D_{\mathrm{KL}} < \ln(1+\chi^2)$ and strict convexity of $g(\epsilon) = C(\epsilon)\ln 2 - \frac{1}{2}\ln(1+\epsilon^2)$, and added the concrete numerical separation example ($\log_2 N = 1026, \epsilon = 0.9, p = 0.6$).
- **Packaging**: Refreshed `paper.pdf`, `README.md` (with 3-flag Build Parity block), `CITATION.cff` (`1.0.1`), and `SHA256SUMS`. Verifier files (`verify_sherstov_2612_49123_lpn_memory.py`, `.c`, and Lean file) are unchanged from `1.0.0`.

## 1.0.0 (2026-12-31)
- Initial release candidate of *Sharper Quantitative Bounds for Learning Parity with Noise Memory Lower Bounds* sharpening four quantitative components of Sherstov and Storozhenko (arXiv:2612.49123v1).
- Includes all six alignment guards (noise convention separation, upper-bound-only scope of Theorem 1, verbatim Theorem 3 definitions, rectangle-condition justification for k < N, high-confidence Fano regime separation, and preserved source grant/AI disclosure).
- Corrected transcendental fixed point parenthetical in Theorem 3 to alpha_opt ~ 1.52981 (16 alpha_opt ~ 24.477 < 24.48).
- Includes dual-mode pure-integer Python, ISO C99, and Lean 4.35.0 verification files with internal header/sentinel labels sanitized.
