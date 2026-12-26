# Asymmetric Multi-Negative GCD Collapse, Frobenius Absorption, and Global U-ary Packing for Composite Moduli on the Lorentz Cut-Cone Boundary

**Version**: 1.0.3  
**Author**: Henry Chan Jung (ORCID: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))  
**Affiliation**: B2AGI · TRANSOPERABILITY ([https://www.transoperability.com/](https://www.transoperability.com/) · [https://www.transoperability.org/](https://www.transoperability.org/))  
**Concept DOI (all versions)**: `doi:10.5281/zenodo.25443923`  
**Previous version (v1.0.2)**: `doi:10.5281/zenodo.25544491`  
**License**: Creative Commons Attribution 4.0 International (`CC-BY-4.0`)

## Overview

This paper resolves both open problems posed in our preceding work on logarithmic $U$-ary power annihilation and composite-modulus bounded-weight extremal heights $H^*_U(p, q)$ on the Lorentz cut-cone boundary of two-plane gravitational lensing:

1. **Global $U$-ary Packing for General Odd Moduli $G = \prod_{i=1}^k p_i^{e_i}$ (Theorem 2.1)**: Direct global geometric $U$-ary packing $b_{j+2} \equiv U^j b_2 \pmod G$ ($\gcd(b_2, G) = 1$, $0 \le j \le \lceil \log_U G \rceil - 1$) achieves complete annihilation $\Sigma_U(p; G) = \mathbb{Z}/G\mathbb{Z}$ at the minimal count $t = \lceil \log_U G \rceil$ among single-block thin components—valid even when $\gcd(U, G) > 1$—never needing more components than factor-by-factor orthogonal CRT $U$-ary packing $\sum_{i=1}^k \lceil \log_U(p_i^{e_i}) \rceil$ and saving $\Delta_t(G, U) \in \{0, 1, \dots, k - 1\}$ of them.
2. **Asymmetric Multi-Negative GCD Collapse & Frobenius Absorption (Lemmas 3.1–3.2, Theorem 3.3)**: For any multi-negative block partition $q = (q_1, \dots, q_s)$ ($s \ge 2$, $q_j \ge 2$, $Q = \sum_{j=1}^s q_j$, $G = \gcd(q_1, \dots, q_s)$), Frobenius balance dissolves every non-shared prime factor $p \mid q_j$ ($p \nmid G$). Within the partition class of Theorem 3.3 (a main background, $O(1)$ thin blocks, and one macroscopic outlier), coprime negative blocks ($G = 1$) collapse to $\lim_{P \to \infty} H^*_U(p, q)/P = 1/Q$ at $t = 0$ and $U = 1$, while shared-GCD blocks ($G \ge 3$ odd) face a subgroup obstruction through $d = \gcd(b_2, \dots, b_{t+1}, G)$ when $d \nmid E$ and recover $1/Q$ when $\lceil \log_U G \rceil$ global $U$-ary thin components are used. Universal block-triangular and outlier-sharing orbit matrices realize all outlier fractions $\gamma \in (0, 1)$.

## Changes from Version 1.0.2

See `CHANGELOG.md` for full details. In summary, Version 1.0.3 corrects the missing $(-1)^{\mathrm{piv}+1}$ sign factor in eq. (13) and states the explicit closed form of $w \in \mathbb{Q}$, sharpens hypotheses and block lower-triangular terminology in Lemma 3.2 and Theorem 3.3, updates Kneser (1955) and companion citation metadata, and standardizes the checksum manifest filename to `SHA256SUMS.txt`.

## Package Contents

The archive `asymmetric-multi-negative-gcd-collapse-frobenius-reproduction-1.0.3.zip` unpacks into a single top-level directory `asymmetric-multinegative-gcd-collapse_1.0.3/` containing:

- `asymmetric-multinegative-gcd-collapse_1.0.3.pdf` — Compiled manuscript (9 pages A4)
- `main.tex` — LaTeX source (`pdflatex`, 3 passes)
- `fig_asymm_multigcd.pdf` — Vector figure embedded in the manuscript
- `verify_asymm_multigcd.py` — Standalone pure-Python exact rational verifier (zero floats, zero asserts)
- `CITATION.cff` — Machine-readable citation metadata
- `CHANGELOG.md` — Version history
- `README.md` — Package documentation
- `RUN_RECORD.md` — Exact build and verification record
- `SHA256SUMS.txt` — SHA-256 checksums for all payload files inside the archive

## Independent Verification

```bash
unzip asymmetric-multi-negative-gcd-collapse-frobenius-reproduction-1.0.3.zip
cd asymmetric-multinegative-gcd-collapse_1.0.3
sha256sum -c SHA256SUMS.txt
python3 -I -S -B verify_asymm_multigcd.py
python3 -I -S -B -O verify_asymm_multigcd.py
python3 -I -S -B verify_asymm_multigcd.py --negative   # expected exit code 2
```

Concept record (all versions): https://doi.org/10.5281/zenodo.25443923

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648153
