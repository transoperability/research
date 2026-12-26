# FDAAA 801 Reporting Inversion, Disclaimer-Corrected Attrition, and Exact Quartet-Envelope Tail Bounds Across 19,734 Resolved Clinical Trials

- **Version:** 1.0.2 (December 25, 2026; version DOI pending assignment)
- **Previous public versions:** 1.0.1 (`doi:10.5281/zenodo.25610959`) · 1.0.0 (`doi:10.5281/zenodo.25535218`)
- **Concept DOI:** `doi:10.5281/zenodo.25535217`
- **Author:** Henry Chan Jung / B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/` · `https://www.transoperability.org/`) · ORCID `0009-0007-6512-3326`

## Quick Verification

All five scripts replay deterministically from the frozen census table `vita54_ct_census_19734.tsv` (19,734 rows, 1,219,840 bytes). Note: the upstream ClinicalTrials.gov APIv2 extraction script defining derived flags and `whyStopped` keyword/negation rules is not bundled in this archive.

```bash
# 1. Census descriptive counts (27/27 checks; unknown CLI flags exit 2)
python3 -I -B -W error verify_vita54.py
python3 -I -B -O -W error verify_vita54.py
# Expected: PY_VERIFY_STATUS=PASS checks=27_27

# 2. Quartet envelope & Cantelli bounds (Modes 1/3/6/7 + P2/P3/P4/enroll>=20; unknown flags exit 2)
python3 -I -B -W error verify_vita54_envelope.py
python3 -I -B -O -W error verify_vita54_envelope.py
# Expected: PY_VERIFY_STATUS=PASS fails=0 mode=none
python3 -I -B verify_vita54_envelope.py --negative-control aug
# Expected: NEGATIVE_CONTROL_STATUS=REJECTED_AS_EXPECTED fails=11 mode=aug
python3 -I -B verify_vita54_envelope.py --negative-control shuf
# Expected: NEGATIVE_CONTROL_STATUS=REJECTED_AS_EXPECTED fails=11 mode=shuf

# 3. Exact truncated-polynomial hypergeometric tail & swap radii (unknown flags exit 2)
python3 -I -B -W error verify_vita54_exact_tail.py
python3 -I -B -O -W error verify_vita54_exact_tail.py
# Expected: PY_TAIL_STATUS=PASS fails=0 mode=none
python3 -I -B verify_vita54_exact_tail.py --negative-control aug
# Expected: NEGATIVE_CONTROL_STATUS=REJECTED_AS_EXPECTED fails=13 mode=aug

# 4. ISO C99 UBSan-checked verifiers
gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic -fsanitize=undefined verify_vita54_c99.c -o /tmp/v54_c99 && /tmp/v54_c99
# Expected: C_VERIFY_STATUS=PASS fails=0
gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic -fsanitize=undefined verify_vita54_envelope_c99.c -o /tmp/v54_env && /tmp/v54_env
# Expected: C_V54_ENV_STATUS=PASS total=19734 rr=9976 fails=0
```

## Lean 4 Files

`Vita54QuartetEnvelope.lean` and `Vita54TrialCensusLaw.lean` are pure `Init`-only companions carried forward unchanged. Lean 4 was not installed in the build container, so compilation was not re-executed here.

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643810
