# Exact Obstruction Collapse for All 7-Smooth Integers, Master Realization Lemma, and Sharp Prime Reduction in Three-Block Open Realizability (Version 1.0.1)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.1  
**DOI:** `10.5281/zenodo.25490892` (Previous version: `10.5281/zenodo.25411234`)  
**License:** CC-BY-4.0

## Summary of Version 1.0.1 Changes (Post-Release Review)

- Simplified and corrected the interval-count estimate in the proof of Theorem 3(a), removing the unnecessary case split on $p_3 \in \{2, 3, 4\}$ and the invalid monotonicity parenthetical for $p_2 \mapsto \lfloor p_2/2 \rfloor - \lfloor p_2/p \rfloor$: the strict inequality $|I| > \frac{27}{22} p_3 - 1 > p_3 - 1$ already implies $|I| \ge p_3$ for every $p_3 \ge 2$ because $|I|$ is an integer.
- Tightened regime (i) in Open Question 1 and Table 2 to note that $p \mid p_2$, $p \nmid p_3$, $p_2 \ge 3p_3$ is already covered by Theorem 3(a).
- Updated author/version metadata, separated Acknowledgments and AI Disclosure sections, and kept the companion verifier (`verify_smooth7_collapse_and_prime_reduction.py`) and Figure 1 (`fig_smooth7_collapse_and_prime_reduction.pdf`) byte-identical to Version 1.0.0.

## Reproduction

```bash
python3 -I -S -B verify_smooth7_collapse_and_prime_reduction.py
python3 -O -I -S -B verify_smooth7_collapse_and_prime_reduction.py
python3 -I -S -B verify_smooth7_collapse_and_prime_reduction.py --negative
sha256sum -c SHA256SUMS.txt
```

## Build Record (Deposited PDF)

- **Filename:** `exact-obstruction-collapse-all-7-smooth_1.0.1.pdf`
- **Tool:** `pdflatex` (3 passes, 0 warnings, 0 overfull/underfull boxes)
- **Producer:** `pdfTeX-1.40.24`
- **CreationDate:** `Mon Dec 21 13:20:11 2026 UTC`
- **Pages:** `9`
- **Bytes:** `517928`
- **SHA-256:** `2c44d262747c154bca1b0786843a10dcc815cdbfc4feaecf38d7ec08218dd930`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25490892
