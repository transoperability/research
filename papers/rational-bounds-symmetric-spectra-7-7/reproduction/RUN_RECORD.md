# Build and Verification Record

## Manuscript Build

- File: `n7_lpsd_rational_bounds_1.0.0.pdf`
- Compiler: `pdflatex` (3 passes, zero warnings, zero overfull/underfull boxes)
- Producer: `pdfTeX-1.40.24`
- CreationDate: `Wed Dec 23 17:44:56 2026 UTC`
- Pages: 8
- Size: 369881 bytes
- SHA-256: `086ea64bf123de3125f29d0f5ef90d8ad317a84c6e9eaefa712cb8b966d7369b`

## Exact Rational Verification

- Script: `scripts/verify_n7_lpsd_bounds.py`
- SHA-256: `b28015e84d8ef2915a67c64bc77b1ea74c4366dbc2474b419b13aaf2155d54b5`
- Modes tested: `python3 -I -S -B -W error` and `python3 -O -I -S -B -W error`
- Byte-identical stdout across standard and `-O` modes: YES
- Negative control (`--negative`): exit code `2` (4/4 perturbed traps rejected)

### Verifier Output

```text
CHECK1_722: PASS | alpha=133/250 t=-117/133 beats_reg_7gon=True min_det=17378842971057/138630873846125000
CHECK2_732: PASS | alpha=37/50 t=-13/37 triples=35/35 beats_reg_7gon=True min_det=277942933/310858830000
CHECK3_723_CUBE: PASS | alpha=2/3 t=-1/2 tight=18/21 strict=3/21 rank(P o P)=6
CHECK4_723_DELSARTE_EQ: PASS | c>27/50 alpha_eq>33/50 t_eq>-17/33 f(1)=599/100 f(0)=-207/200 f(27/50)=-63180657/62500000
OVERALL: PASS (4/4 exact rational checks)
```

## Source File Checksums

- `main.tex`: `2a541873927a461399be081a1b5a8f71c3455d1e4cb7fecf9b13b4f692f73bf8`
- `CITATION.cff`: `4df5faedb2a2ff4ca8d7ef692a4084df0abb4af23a2120073874381dd7e2d78a`
- `scripts/verify_n7_lpsd_bounds.py`: `b28015e84d8ef2915a67c64bc77b1ea74c4366dbc2474b419b13aaf2155d54b5`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25578799
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
