# Mod-9 Tridecic Lift at Modulus 3^41

**Title:** Mod-9 Tridecic Lift at Modulus $3^{41}$: Breaking the $k \equiv 1 \pmod{3}$ Cancellation ($31/14/21$), $28$-Term Contiguous $Q_9^{13}$, and Eleven-Level Twin Repunit Re-Convergence  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)  
**Version:** 1.0.0  
**Archive status:** Preprint archive  
**Web:** https://www.transoperability.com · https://www.transoperability.org

## Contents
- `paper/main.tex` — LaTeX source (3 pages A4)
- `paper/main.pdf` — Compiled PDF
- `paper/fig_tridecic_3p41.pdf` — Vector figure (panels a and b)
- `verification/verify_mod36472996377170786403_tridecic.py` — Pure Python stdlib read-only exact verifier (`passed=66 failed=0`, dual-mode deterministic)
- `CHANGELOG.md`, `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`

## Reproducing
```bash
python3 -I -B verification/verify_mod36472996377170786403_tridecic.py
python3 -I -B -O verification/verify_mod36472996377170786403_tridecic.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25437778
