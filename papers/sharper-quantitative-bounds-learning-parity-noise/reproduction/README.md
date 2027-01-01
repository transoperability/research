# Sharper Quantitative Bounds for Learning Parity with Noise Memory Lower Bounds

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · www.transoperability.com
- **Version:** 1.0.4 (January 1, 2027)
- **Manuscript:** `paper.pdf` (4 pp. A4)
- **What changed in 1.0.4:** Post-release review revisions — identified $P'_t = \Pr[\tau=t]$ from Lemma 3.7 and proved the improvement factor $>\max(1,t\xi)$ in Theorem 2; qualified Table 1 as the asymptotic Fano ratio $p/p_*(\epsilon)$ ($N\to\infty$) and justified $D_{\mathrm{KL}}<\ln(1+\chi^2)$ via strict Jensen; added the sparse-row symmetry and optimality proof for $16\alpha_{\mathrm{opt}}\,ns$ in Theorem 3; sharpened the Theorem 4 derivation to denominator $7.23$ (and a fortiori $7.3$), completed the $k<N$ argument, added Raz (2016) and Fano (1961) references, clarified Theorem 1 ($\epsilon=1$ and parity scope) and Lean 4 scope, placed the canonical `Use of AI tools.` paragraph before References, and synchronized verifier SHA-256 hashes.
- **What changed in 1.0.3:** Added the explicit proof of the optimized threshold $(k+r)(d+r) < 16\alpha_{\mathrm{opt}}\,ns \approx 24.477\,ns$ at the end of the proof of Theorem 3, with the rectangle bound $d' < s\log_2\frac{n}{k'-s}$.
- **What changed in 1.0.2:** Restored the $r \ge 4096$ and $(k,d,r)$ rectangle-condition hypotheses in Theorem 3 and Table 1 and replaced bracketed source labels with arXiv:2612.49123v1 numbering (`Proposition 5.8`, `Lemma 3.7`, `Lemma 6.16(ii)`, `Proposition 7.2`, `Proposition 8.1`).
- **What changed in 1.0.1:** Revisions following post-release review — corrected the Fano vs. $\chi^2$ asymptotic regime comparison in Theorem 4, Abstract, Key idea, and Table 1 to use the exact noise-dependent threshold $p_*(\epsilon) = C(\epsilon)\ln 2 / \ln(1+\epsilon^2) \in (1/2, 1)$ (tending to $1/2$ as $\epsilon \to 0$), added the explicit $p \ge 1/2$ success-probability hypothesis to the $7.3\epsilon^2$ sample bound, and included the complete proof of $p_*(\epsilon) \in (1/2, 1)$.
- **Verification files:**
  - `verify_sherstov_2612_49123_lpn_memory.py` (SHA-256 `a3811f1cc76d0e6ab7d1b1139d7667dc71ce0d57e6fdd9a0f04ad344e22319ef`)
  - `verify_sherstov_2612_49123_lpn_memory.c` (SHA-256 `22ab3f23c18d0b70437d4d1c26d3822945e840e589340231d71f395581acf3db`)
  - `sherstov_2612_49123_lpn_memory_formal.lean` (SHA-256 `3558df0f27eaf53252e431d2f6cfa61b85852ddec021cd4ebd6abb9ff3cc2040`)

## Build Parity
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_sherstov_2612_49123_lpn_memory.py
python3 -I -B -O verify_sherstov_2612_49123_lpn_memory.py
```
Both execution modes and ISO C99 compilation of `verify_sherstov_2612_49123_lpn_memory.c` produce byte-identical stdout (SHA-256 `b9bf236e3ee53a946e55da79e988110b572753a9745a264cac4989de9fcc417a`).
Negative controls (all exit 1): `--negative 1` (Part 1 Chernoff base), `--negative 2` (Part 2 forecast recurrence), `--negative 3` (Part 3 factor-16 dilation), `--negative 4` (Part 4 size-N denominator).
- **Source baseline:** A. A. Sherstov and A. A. Storozhenko, *An Optimal Memory Lower Bound for Learning Parity with Noise*, arXiv:2612.49123v1 (2026).
- **Prior work note:** No conflicting follow-up to arXiv:2612.49123v1 was found in a limited search.
- **License:** CC-BY-4.0 (manuscript & verification code)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25866807
