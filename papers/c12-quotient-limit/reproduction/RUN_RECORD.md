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
WITNESS_SHA16=bee5a37115462e01
WIT 6 4 untwisted 1 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 6 4 untwisted 2 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 6 4 untwisted 3 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 6 4 untwisted 4 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 3 untwisted 1 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 3 untwisted 2 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 3 untwisted 5 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 3 untwisted 6 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 4 untwisted 1 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 4 untwisted 2 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 4 untwisted 3 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 4 untwisted 4 sym= True rq= True tie= True morse= True dmin_gt0= True
WIT 7 4 point_inv 2 sym= True rq= True tie= True morse= True dmin_gt0= True
PROFILES {'untwisted': [4, 4, 4], 'half_twist': [0, 0, 0], 'point_inv': [0, 0, 1]}
TOTALS untwisted=12 half_twist=0 point_inv=1
NEGATIVE_CONTROLS=PASS dmin_const= 0 dmin_zero_phi= 0
WITNESS_TAMPER_REJECT=PASS
ORDER_CHECK=PASS
OVERALL=PASS
```

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618619
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
