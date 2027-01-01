# Pivot-Optimal Apéry Envelopes and Progressive-Step Surplus Peeling for Arbitrary Coprime k-Tuples

**Version:** 1.0.10 (January 1, 2027)
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)
**Concept DOI:** `10.5281/zenodo.25624726`
**Previous version DOI (v1.0.8):** `10.5281/zenodo.25853534`

## Archive Integrity (this candidate)
- `paper/main.pdf`: `5` pages, A4 (`595.276 x 841.89 pts`), `184501` bytes, SHA-256 `421ec3dead6d1f366349f0fb10aa5282807256a9f4e65136f9117e2aa7002649`
- `paper/main.tex`: `35584` bytes, SHA-256 `fad9f39b7990107f26f34bcf9a63c8d43ac0a84519c11b3af6ba5e5693d92471`
- `verification/verify_self_w2_p01_oq33.py`: `24295` bytes, SHA-256 `1b99db3a45bcaebb22291b7cd2b1778c80b647217d68862547d6d4c85bbb4f3b`
- `CITATION.cff` — Citation metadata (`version: "1.0.10"`, `type: article`).
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.txt` — Dynamic verification and build record generated directly from this candidate PDF.
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Verification
```bash
python3 -I -B -W error verification/verify_self_w2_p01_oq33.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq33.py
python3 -I -B -W error verification/verify_self_w2_p01_oq33.py --negative
python3 -I -B -W error verification/verify_self_w2_p01_oq33.py --scan40
python3 -I -B -W error verification/verify_self_w2_p01_oq33.py --scan80
```
- Standard & `-O` stdout SHA-256: `308eebf2f230e17689f8e7c357335d842ef0f868d355c4926511b4c6424029d8`
- Summary: `SUMMARY PASSED=25 FAILED=0 PROG_CASES=9 WIN_INTS=352 PIVOT_CHECKS=6 SHARP_CHECKS=6` (`--negative`: `FAILED=1`, exit `1`; `--bogus`: exit `2`).
- `--scan40`: `SCAN40 STATUS=PASS TRIPLES=7669 PRUNED=8857/15338 VIOLATIONS=0 TIES=0 MARGIN1=420 MARGIN2=366 DIST=5975/1069/625 E0_ZERO=4257`
- `--scan80` (approx. 93 s): `SCAN80 STATUS=PASS TRIPLES=66175 PRUNED=63263/132350 VIOLATIONS=0 TIES=0 MARGIN1=1533 MARGIN2=1315 DIST=46745/11834/7596 E0_ZERO=29762`

Concept record (all versions): https://doi.org/10.5281/zenodo.25624726

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858581
