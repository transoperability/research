# Centroid branch majorization and the twenty-nine-term transmission gap in trees (v1.0.1)

Reproducible pure-integer verification and LaTeX source for Tamura--Palacios--Petojevic Conjecture 7.2 at $k=29$ ($n \ge 58$), part of the `SELF-24806683` lineage (`doi:10.5281/zenodo.24806683`).

## Verification

Fast certificate and boundary check (< 1 s):

```bash
python3 -I -B verification/verify_hta_dk29.py
```

Full exhaustive partition and multi-level $(d, c_1)$ search (matches `verification/expected.txt`, 1,951,221 checks):

```bash
python3 -I -B verification/exhaustive_search_dk29.py
```

Note: `verification/verify_hta_dk29.py` completes in under 1 s; `verification/exhaustive_search_dk29.py` exceeds 120 s on typical hardware.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25509572
