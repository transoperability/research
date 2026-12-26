# Component-root bounds and negation collisions in scope grammars

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Keywords:** scope grammar, read-once Boolean functions, operator words, B2AGI, Transoperability, Theory of Transoperability, ToT
- **Version:** 1.0.3 (16 December 2026; prior v1.0.1 DOI: `10.5281/zenodo.24981064`)

## Verification

From the extracted archive root:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_scope_grammar.py
python3 -I -B verification/verify_two_neg_regimes.py
python3 -I -B raw/build_scope_certs.py
```

Standalone C enumerators (`raw/check_conj712.c`, `raw/check_suffix_flip.c`, `raw/check_t0_bound.c`): compile with `cc -O3 -std=c11` and run without arguments.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25395543
