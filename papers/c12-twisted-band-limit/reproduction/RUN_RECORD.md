# Run Record (1.0.1)

Command (standard): `python3 -I -S -B -W error evidence/verify.py`
Command (optimized): `python3 -I -S -B -W error -O evidence/verify.py`
Dual-mode byte diff: 0 bytes; stderr: 0 bytes.

Negative / tamper / unknown-flag exit codes:
- `--negative`: exit 1
- `--tamper`: exit 1
- `--bogus`: exit 2

```
AST_SELF_AUDIT=PASS viols=[]
WITNESS_SHA16=d1917e5ebbe33ae8
WIT 6 4 half_twist 0 ord= 2 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 6 4 half_twist 1 ord= 2 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 6 4 half_twist 2 ord= 2 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 6 4 half_twist 3 ord= 2 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 6 4 point_inv 2 ord= 2 eig= True rq= True rs= True morse= True status= COLLAPSE_1551_FIN1331
WIT 6 4 point_inv 3 ord= 2 eig= True rq= True rs= True morse= True status= COLLAPSE_1551_FIN1331
WIT 7 3 half_twist 0 ord= 7 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 7 3 half_twist 1 ord= 7 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 7 3 point_inv 0 ord= 2 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 7 3 point_inv 1 ord= 2 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 7 4 half_twist 0 ord= 7 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 7 4 half_twist 1 ord= 7 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 7 4 point_inv 2 ord= 2 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
WIT 7 4 point_inv 3 ord= 2 eig= True rq= True rs= True morse= True status= LIMIT_PERFECT_1331
LIMIT_PROFILES {'half_twist': [4, 2, 2], 'point_inv': [0, 2, 2]}
LIMIT_TOTALS half_twist=8 point_inv=4 collapsed_at_inf=2
NEGATIVE_CONTROLS=PASS dmin_const= 0 dmin_zero_phi= 0
WITNESS_TAMPER_REJECT=PASS
ORDER_CHECK=PASS
OVERALL=PASS
```

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618808
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
