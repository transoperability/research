# Run Record — Version 1.0.2 (December 25, 2026)

- **Version:** 1.0.2 (preprint; version DOI pending assignment)
- **Previous public versions:** 1.0.1 (`doi:10.5281/zenodo.25610959`), 1.0.0 (`doi:10.5281/zenodo.25535218`)
- **Concept DOI:** `doi:10.5281/zenodo.25535217`
- **LaTeX Build:** 3-pass `pdflatex`, 7 pages US Letter, `OVERFULL=0`, `UNDEF=0`, `HYPERREF_WARN=0`, 426,808 bytes.
- **Frozen Census TSV:** `vita54_ct_census_19734.tsv` (`19,734` rows, `1,219,840` bytes, SHA-256 `fb0cc549640ff5e58f0c0ba097f0fb2ec03dc5e572976c05fa7bf74a161d158e`). Note: upstream APIv2 extraction script is not bundled in this archive.
- **Python Verifiers (dual-mode `python3 -I -B -W error` vs `-O`, 0-byte diff, 0-byte stderr, `--bogus` exits 2):**
  - `verify_vita54.py`: `PY_VERIFY_STATUS=PASS checks=27_27`
  - `verify_vita54_envelope.py`: `PY_VERIFY_STATUS=PASS fails=0 mode=none` (includes subcohort Cantelli checks `P2=1633`, `P3=9531`, `P4=29626`, `enroll>=20=1888`; `--negative-control aug` and `--negative-control shuf` both exit 0 with `NEGATIVE_CONTROL_STATUS=REJECTED_AS_EXPECTED fails=11`)
  - `verify_vita54_exact_tail.py`: `PY_TAIL_STATUS=PASS fails=0 mode=none` (`--negative-control aug` exits 0 with `NEGATIVE_CONTROL_STATUS=REJECTED_AS_EXPECTED fails=13`)
- **Lean 4 Companions:** `Vita54QuartetEnvelope.lean` and `Vita54TrialCensusLaw.lean` carried forward unchanged; Lean 4 compiler not installed in this container (not re-executed locally).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25643810
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
