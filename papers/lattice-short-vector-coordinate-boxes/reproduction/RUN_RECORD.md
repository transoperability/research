# Run Record (Version 1.0.3)

- Date: 2026-12-14
- Python: 3.11.2 (Linux-6.12.105+-x86_64-with-glibc2.36)
- Deterministic check: `-I -B` vs `-I -B -O` byte-identical (0-byte diff).

## Verifier Replay

Command:
```bash
python3 -I -B verification/check_lattice_box.py
python3 -I -B -O verification/check_lattice_box.py
```

Output:
```text
LATTICE_BOX_PASS checks=13 fails=0 bases2d=496 example=5/4 k0=1x1/8_vs_4 d4_skew=944_vs_24 e8_box=30405374_vs_ell=240_kiss=240 positive_checks=2 rejection_checks=3
```
