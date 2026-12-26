# MOD1144561273430837494885949696427-ICOSIC 1.0.1

Exact icosic (`m = 20`) 2nd-level closure of the 3-adic generating series `y(sigma) = (1 + sigma/2 + 54 Q(sigma))^(1/2)` modulo `3^63 = 1144561273430837494885949696427`, including the mod-9 support of `Q_9(sigma)^20` and the exact `B = 3^13` quadratic ceiling modulo `3^66`.

## Contents
- `paper/main.tex` — LaTeX source
- `paper/main.pdf` — Compiled PDF (4 pp. A4)
- `paper/fig1_icosic_3p63.pdf` — Figure 1 PDF
- `paper/generate_fig.py` — Figure generator script
- `verification/verify_mod1144561273430837494885949696427_icosic.py` — Pure-stdlib read-only exact verifier (76 checks, strict CLI with `--mutate 1`, `2`, or `3` and `--negative`)
- `RUN_RECORD.md` — Verification and audit record
- `CHANGELOG.md` — Version history
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — Root SHA-256 manifest

## Verification
```bash
python3 -I -B verification/verify_mod1144561273430837494885949696427_icosic.py
python3 -I -B -O verification/verify_mod1144561273430837494885949696427_icosic.py
sha256sum -c SHA256SUMS
```

Both modes print `passed=76 failed=0` with exit code `0` and identical output.
Mutation/negative checks (`--mutate 1`, `--mutate 2`, `--mutate 3`, `--negative`) exit with code `1` (`passed=75 failed=1`); invalid arguments exit with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25539262

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25619361
