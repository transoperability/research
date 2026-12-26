# Asymmetric-Mode Unimodal Mean--Variance Bounded-Support Expectile Envelopes (Version 1.0.3)

**Title:** Asymmetric-Mode Unimodal Mean--Variance Bounded-Support Expectile Envelopes: Mode-Shifted Cubic Tangency, Reflection Inversion, and Strict Compression  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, https://b2agi.com, https://www.transoperability.com, https://www.transoperability.org, ORCID: `0009-0007-6512-3326`)  
**Version:** Version 1.0.3, 25 December 2026  
**Previous public version DOI:** `doi:10.5281/zenodo.25561628` (prior `doi:10.5281/zenodo.25552680`, `doi:10.5281/zenodo.25537768`)  
**Concept DOI:** `doi:10.5281/zenodo.25537767`  
**Related series Concept DOI:** `doi:10.5281/zenodo.24961794`

## Summary of Changes from Version 1.0.2
- Completed Proposition 3.2 (Strict Compression): added the $\tau = \tau_{\mathrm{cross}}$ ($t^* = m_0$) weak-compactness case, linked $t^*$ to Lemma 2.1, clarified $S_{\mathrm{gen}}(t^*) = \mathbb{E}[Q(X^*)]$, and replaced the uniform-component sentence with the conditional argument $\mathbb{P}(X^* \notin \mathcal{Z}(Q)) \ge \mathbb{P}(Z^* \neq 0) > 0$.
- Completed Theorem 3.1: justified $m_Z \in (L, R)$, proved $a > 0$ and the exact factorizations for $\operatorname{sign}(b) = \operatorname{sign}(g_k(z_L))$ and $Q'(R) \le \psi_k'(R) \iff g_k(R) \le 0$, proved $z_1 \in (L, m_Z)$ and $z_2 > z_L$ in the interior regime, and proved $h \ge 0$ on $[k, R]$ via the cubic $P(z) = 2z h(z)$.
- Completed Lemma 2.1 (monotonicity, root equality, removal of ill-defined $S_{\mathrm{asym}}(m_0)$ formula, and $m_0 = 1$ edge case $\tau_{\mathrm{cross}} = 1$) and added a self-contained two-line Bhatia--Davis derivation of the variance band (2).
- Corrected Concept DOI from `10.5281/zenodo.24961794` to `10.5281/zenodo.25537767`, separated `10.5281/zenodo.24961794` as the related series citation, and added prior-work framing citing Hu--Chen--Mao (2024), Bernard--Kazzi--Vanduffel (2020), and Li et al. (2018).
- Added the explicit W2 general-class witness `{19/60, 1}` with weights `(36/41, 5/41)` and corrected the exact gap arithmetic to `9/164 - 27/520 = 63/21320` (note: an earlier review note listed `81/13520`).
- Bundled reproducible pure-stdlib AST auditor `verification/verify_ast.py` (`divs=0, floats=0, asserts=0, evals=0`), clarified coherence for $\tau \ge 1/2$, marked W4 reflected columns in Table 1, wrote out $\psi_{k,\alpha}(z)$, and updated author/metadata URLs.
- External note: Zenodo live metadata for record `10.5281/zenodo.25561628` must be checked externally (this offline package does not edit Zenodo).

## Reproduction Commands
```bash
python3 -I -S -B -W error verification/verify_release.py
python3 -O -I -S -B -W error verification/verify_release.py
python3 -I -S -B -W error verification/verify_ast.py
sha256sum -c SHA256SUMS
```

## Contents
- `paper/main.tex` — LaTeX source
- `paper/main.pdf` — Compiled manuscript (7 pp., A4)
- `verification/verify_release.py` — Pure-rational exact verifier (`divs=0, floats=0, asserts=0, evals=0`)
- `verification/verify_ast.py` — Pure-stdlib AST auditor for `verify_release.py`
- `CITATION.cff` — Citation metadata
- `CHANGELOG.md` — Version history
- `RUN_RECORD.txt` — Recorded verification and AST audit output
- `SHA256SUMS` — SHA-256 checksums

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620457
