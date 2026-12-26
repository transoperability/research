# Run Record

## Environment

- Python 3 (isolated standard-library execution: `-I -S -B -W error` and `-O -I -S -B -W error`)
- TeX Live (`pdflatex`, 3 passes, zero warnings, zero overfull boxes)

## Verification Transcript

```text
CHECK1_UNIQUENESS pairs=9 narrow_lt13_nodes=111 narrow_c13_nodes=156 narrow_c13_sols=1 full_total=423 full_c13_k2_surv=1 status=PASS
CHECK2_DIRECT_I2 b1_ones=9 b1_zeros=20 b2_ones=117 b2_zeros=228 fail_s22=48 fail_s18=38 fail_s14=47 status=PASS
CHECK3_GRID_CAPACITY m4=3 m6=7 m8=13 m10=21 status=PASS
CHECK4_BALANCED_LADDER wm_count=44 ladder_range=2..43 small_n=6 gain_gt=29.5 status=PASS
STATUS=PASS_ALL
TOTAL_FNV1A_64=d0f4f2c4830108a3
```

- Dual-mode (`-I -S -B -W error` vs. `-O -I -S -B -W error`): byte-identical stdout (`diff` exit 0), empty stderr.
- Negative control (`--negative`): exits with status `2` (`VERIFY_FAIL: Narrower-box C=13 uniqueness failed`).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25651398
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
