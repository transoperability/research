# Exact Integer Plaquette Allocation Under Heterogeneous Error and Fatigue Weights in k-Dimensional Lockstep Fault Detours (v1.0.1)

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**ORCID:** 0009-0007-6512-3326  
**Website:** https://www.transoperability.com  
**Date:** January 2, 2027 · Version 1.0.1  
**Concept DOI:** https://doi.org/10.5281/zenodo.25405141  
**Previous version (1.0.0):** https://doi.org/10.5281/zenodo.25405144  

## Contents
- `self-w2-p01-oq10-1.0.1.pdf` — compiled A4 manuscript (5 pages)
- `paper/main.tex` — LaTeX source
- `verification/verify_self_w2_p01_oq10.py` — standalone exact Python verifier (standard library only, using `fractions.Fraction`)
- `out_norm.txt`, `out_opt.txt`, `out_neg.txt` — captured dual-mode and negative-control verification outputs
- `RUN_RECORD.txt` — verification command summary
- `CHANGELOG.md` — version history
- `CITATION.cff` — citation metadata
- `SHA256SUMS` — SHA-256 checksums for all archive files

## Verification
```bash
python3 -I -B -W error verification/verify_self_w2_p01_oq10.py
python3 -O -I -B -W error verification/verify_self_w2_p01_oq10.py
python3 -I -B -W error verification/verify_self_w2_p01_oq10.py --negative 1
python3 -I -B -W error verification/verify_self_w2_p01_oq10.py --negative 2
python3 -I -B -W error verification/verify_self_w2_p01_oq10.py --negative 3
```
Both standard and `-O` runs exit `0` with byte-identical stdout (`PASSED=22 FAILED=0 COMPOSITIONS=986`, stdout SHA-256 `52e569dbb107537131292aaf337e987c3305d2651c7090eacfc24e6994e29266`). All three `--negative` modes exit `1`, and unknown CLI options exit `2`.

## Checksums (key files)
- `self-w2-p01-oq10-1.0.1.pdf`: `3ae47da5ece9277b403e96d236e6f33140a0770f6ecda4c230b08815084037b5`
- `paper/main.tex`: `16eba0d55ba72e6c8855d0fa38dec58a082910bb3f30464c42cb387802082565`
- `verification/verify_self_w2_p01_oq10.py`: `70b26cf5d9e1d5ef47c2587011026610efd239b6e97369eabde00895e85636d6`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25880037
