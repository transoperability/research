# Why alternation helps predictive regret matching: an exact cycle, an exact contraction and a stability criterion (Version 1.0.3)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
**ORCID:** https://orcid.org/0009-0007-6512-3326
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
**Previous version:** https://doi.org/10.5281/zenodo.25585773 (`v1.0.0`: https://doi.org/10.5281/zenodo.25545564)
**Concept DOI:** https://doi.org/10.5281/zenodo.25545563

## Files

- `main.pdf` — compiled manuscript (Version 1.0.3, December 24, 2026)
- `main.tex` — LaTeX source
- `fig1_prm_separation.png` — Figure 1
- `verify_prm_separation.py` — standalone pure-Python exact rational interval verifier (stdlib only, zero floats, zero asserts)
- `CHANGELOG.md` — version 1.0.3 revision notes
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — SHA-256 checksums for all payload files

## Reproduction

Run the standalone verifier in both standard and optimized modes:

```bash
python3 -I -B verify_prm_separation.py
python3 -I -B -O verify_prm_separation.py
```

Both produce identical output exiting with code `0`. To verify the negative control:

```bash
python3 -I -B verify_prm_separation.py --negative
```

This exits with code `1` (`VERIFICATION_FAILED: NEGATIVE_CONTROL_1STEP_NOT_CONTRACTIVE`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25606540
