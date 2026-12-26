# When Do the Powers of an Element Fix the Spectrum of Its Multiplication? Train Algebras with Engel Weight-Zero Ideal

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.0 (December 26, 2026)

## Contents

- `paper/main.pdf`, `paper/main.tex` — manuscript PDF (11 pages Letter, 335,133 bytes) and LaTeX source
- `verification/verify_train_algebras.py` — supporting exact rational Python 3 verifier (standard library only; no `assert` statements so normal and `-O` modes match byte-for-byte)
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS` — run record, changelog, citation metadata, and checksums

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_train_algebras.py
python3 -I -B -O verification/verify_train_algebras.py
```

Expected stdout SHA-256 (identical in both modes): `ba11175b662e3e35a96cf15de2b2a56f345fdeb0abca99daa47203fcdc6300a4`.

Note: `verification/verify_train_algebras.py` supports the analytical proofs; it does not replace them, and its rank-4 algebras are mild tests. No Lean formalization is included or claimed.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639553
