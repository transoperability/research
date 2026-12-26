# Clean-Room Replay Record (v1.0.4)

- Date: 2026-12-24
- Package: `metaphysica-modalities-is4-1.0.4` (Concept DOI `10.5281/zenodo.24704836`; previous version `10.5281/zenodo.25551271`, v1.0.3)
- Environment: `Python 3.11.2` (standard library only), `pdflatex` (TeX Live, 3-pass compile, 0 warnings, 0 overfull hboxes, 19 pages A4)

## Verification Commands and Outputs

1. `python3 -I -S -B -W error verification/check_meta_witnesses_v3.py` (and `-O -I -S -B -W error`, byte-identical, exit code `0`):
```
META_WITNESS_V3_OK cs4_bd words=7 models=4 n=3
META_WITNESS_V3_OK cs4_nb words=31 models=8 n=3
META_WITNESS_V3_OK is4_nd words=24 models=4 n=4
META_WITNESS_V3_OK gs4c words=35 models=6 n=3
ALL_META_WITNESSES_V3_VERIFIED
```

2. `python3 -I -S -B -W error verification/check_lemma15_counterexample.py` (and `-O -I -S -B -W error`, byte-identical, exit code `0`):
```
LEMMA15_COUNTEREXAMPLE_OK W=2 bot=0b10 V=0b11 neg_V=0b10 downset=False
```

3. `python3 -I -S -B -W error verification/verify_first_split_cs4_is4_gs4c.py` (and `-O -I -S -B -W error`, byte-identical, exit code `0`):
```
FIRST_SPLIT_PASS le1=(4,4,4,4) le2=(11,11,10,10) le3=(27,25,20,19) nb_collapse=(31,22,22) positive_controls=19/19 negative_controls=4/4
```

4. `python3 -I -S -B -W error verification/verify_first_split_cs4_is4_gs4c.py --negative` (exit code `2`):
```
NEGATIVE_REJECTED: falsified identity DNB=NB failed on 2-world fallible CS4 witness (DNB=3, NB=2)
```

5. Lean 4 certificate: `Lean 4.35.0` is not installed in the revision build environment; `verification/MetaphysicaModalities.lean` and `certificates/meta_lean_cert.log` are preserved byte-identical from v1.0.3.

6. Manifest integrity: `sha256sum -c SHA256SUMS.txt` passed on clean-room extraction of `metaphysica-modalities-is4-1.0.4.zip`.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25648855
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
