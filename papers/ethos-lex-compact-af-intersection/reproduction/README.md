# Compact argumentation signatures on small frameworks and a four-extension obstruction to symmetry

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, abstract argumentation, compact signatures, stable semantics, implicit conflicts, maximal independent sets
- **Version:** 1.0.8 (23 December 2026; prior v1.0.1 DOI: `10.5281/zenodo.24976660`; prior v1.0.6 DOI: `10.5281/zenodo.25552098`; prior v1.0.7 DOI: `10.5281/zenodo.25568217`; verification record in Appendix A)

## Verification

From the extracted archive root:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_ethos_compact_af_v1.py
python3 -I -B verification/verify_ethos_f2_rigidity_v1.py
python3 -I -B verification/verify_ethos_global_min_v1.py
python3 -I -B verification/verify_ethos_e1_orbits_v1.py
```

Standalone C++ verification (`raw/ethos_af_n6.cpp`): compile with `g++ -O3 -std=c++20 -pthread` and run without arguments.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25570386
