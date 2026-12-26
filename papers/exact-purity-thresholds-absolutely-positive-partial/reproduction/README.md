# Exact Purity Thresholds for Absolutely PPT Bipartite States (v1.0.2)

Four-part integration of the exact purity threshold classification $n_0(m)$ for bipartite absolutely PPT quantum states across all local dimensions $m \ge 3$, addressing the unnumbered eventual-threshold question in Section 8 (p. 33) of Tran (2026, `arXiv:2611.01492v1`, Theorems A and B, Proposition 4.3) and Conjecture 6.7 of Ahiable, Kothakonda, and Winter (2026, `arXiv:2608.03390v2`), with an appendix on certificate compression (9,741 -> 5,881 -> 2,157 leaves).

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID `0009-0007-6512-3326`
- **Homepage:** `https://www.transoperability.com/`
- **Version:** 1.0.2 (Previous version: `10.5281/zenodo.25336256`)
- **Build:** 3-pass `pdflatex` (pure stdlib Python verifier, zero floating-point arithmetic)

## Verification

```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Both commands produce byte-identical output and reject 5 adversarial negative controls.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25367702
