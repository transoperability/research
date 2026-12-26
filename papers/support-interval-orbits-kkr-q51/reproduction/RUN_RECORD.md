# Verification of the submitted manuscript

These checks refer to the 13 December 2026 input. The publication build uses Tectonic and a new checksum list.

| Step | Result | Details / Last line |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 8/8 OK (all files except `SHA256SUMS`) |
| `python3 -I -B verification/layers.py` | PASS | `ORBIT_LAYERS_PASS dimensions=2..6 layers_per_dimension=8 comparisons=40 controls=1/1` |
| `python3 -I -B -O verification/layers.py` | PASS | Identical stdout (0-diff vs. `-I -B`) |
| `python3 -I -B verification/verify_nilpotent_class.py` | PASS | `NILPOTENT_CLASS_PASS n_m=1..7 lcs_steps=28 flag_annih=1..6 ut_witnesses=1..4 bound_b=1..20 ast_audit=OK` |
| `python3 -I -B -O verification/verify_nilpotent_class.py` | PASS | Identical stdout (0-diff vs. `-I -B`) |
| `pdflatex main.tex` (3 passes) | PASS | `CLEAN_TEX_LOG` (0 warnings, 0 overfulls, 3 pages) |
