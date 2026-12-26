# Run Record

## Environment

- Python 3 (isolated standard-library execution: `-I -S -B -W error` and `-O -I -S -B -W error`)
- TeX Live (`pdflatex`, 3 passes, zero warnings, zero overfull boxes)

## Verification Transcript

```text
CHECK1_BARRIER_EQUALITY cases=9 status=PASS
CHECK2_CERT n=15 K=12 wmin=10 N_sub=405 B=1/11 ratio=98/75 status=PASS
CHECK2_CERT n=17 K=15 wmin=14 N_sub=561 B=2/29 ratio=854/527 status=PASS
CHECK2_CERT n=21 K=23 wmin=19 N_sub=1029 B=2/41 ratio=589/329 status=PASS
CHECK2_CERT n=31 K=49 wmin=44 N_sub=3131 B=2/89 ratio=788/279 status=PASS
CHECK2_CERT n=51 K=132 wmin=119 N_sub=13617 B=2/239 ratio=3703/795 status=PASS
CHECK3_BAND_COUNTEREXAMPLE b=16 r=2 s=2 D=17 lam=12/17 claimed=15/17 corrected=11/17 status=PASS
STATUS=PASS_ALL
TOTAL_FNV1A_64=e40dd00ef43639c9
```

- Dual-mode (`-I -S -B -W error` vs. `-O -I -S -B -W error`): byte-identical stdout (`diff` exit 0).
- Negative control (`--negative`): exits with status `2` (`VERIFY_FAIL: Unequal cycle volumes at n=15 (377 vs 375)`).

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25578929
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
