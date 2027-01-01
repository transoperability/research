# Verification Run Record

- Manuscript: *Closure of the Pure-Undecic Window at Modulus 3^36: Mod-27 Structure of Q_27^11, 95/120 Decic-Only Decomposition, and (2,1,2,1,2,1) Twin Repunit Re-Convergence* (`1.0.1`)
- Date: 2026-12-31
- Modulus: `3^36 = 150,094,635,296,999,121` (`delta = 3^33 = 5,559,060,566,555,523`)
- Verifier: `verification/verify_mod150094635296999121_undecic.py` (pure Python stdlib, exact integer and `Fraction` arithmetic)
- Script SHA-256: `64adb6514a6bc64489bf05fd7d844806d7faa6404ac622596a563b6086ee815e`
- Dual-mode check (from top-level directory):
  - `python3 -I -B verification/verify_mod150094635296999121_undecic.py` -> exit code `0`
  - `python3 -I -B -O verification/verify_mod150094635296999121_undecic.py` -> exit code `0`
  - Output diff: empty (byte-identical stdout)
- Stdout SHA-256: `f1fb95be9fdf7441b5561faf7848a092cbd69bd1fb08d8dbffa5a0638ef6f183`
- Summary: `SUMMARY: passed=61 failed=0`
- Bundled negative controls:
  - `--negative 1` (`T_32 + 1`) -> `passed=61 failed=1`, exit code `1`
  - `--negative 2` (`Q_27^11` shift-22 coeff `19 -> 20`) -> `passed=61 failed=1`, exit code `1`
  - `--negative 3` (decic mismatch count `95 -> 96`) -> `passed=61 failed=1`, exit code `1`
  - `--bogus` -> exit code `2`
- Typesetting: `pdflatex` (3 passes), 4 pages A4, 0 errors, 0 undefined references, 0 overfull/underfull warnings.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25857692
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 136429 bytes, SHA-256 efbc5864b145d314ffdc48dec64fab40dcf6b4b361bb16aa3decf318a4fc504a. SHA256SUMS lists the deposited bytes.
