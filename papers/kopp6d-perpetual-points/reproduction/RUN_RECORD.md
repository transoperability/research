# Verification & Build Record (Version 1.0.1)

## 1. Exact Rational Verifier (`verification/verify_kopp6d_perpetual_points.py`)
- Runtime: `Python 3.11.2`
- File SHA-256 (byte-identical to v1.0.0): `97d9f8c6a0d366bffa3b75759925d18633be2ba8be0cef1f4906a16637918941`
- Normal mode (`python3 -I -S -B -W error verification/verify_kopp6d_perpetual_points.py`):
  - Exit code: `0`, stderr: empty
  - Stdout: `KOPP6D_VERIFIER_PASS struct=26 sos_grid=150 ivt_roots=(k20_a10:4->8pts,k5_a10:4->8pts,k20_a15:2->4pts)`
  - Stdout SHA-256: `26470e2105a383b92bad7323c3cdb47dbe47c7eda43414fbbfb37ba2405be770`
- Optimized mode (`python3 -O -I -S -B -W error verification/verify_kopp6d_perpetual_points.py`):
  - Exit code: `0`, stderr: empty, stdout byte-identical to normal mode (`26470e2105a383b92bad7323c3cdb47dbe47c7eda43414fbbfb37ba2405be770`)
- Negative control (`python3 -I -S -B -W error verification/verify_kopp6d_perpetual_points.py --negative`):
  - Exit code: `2`
  - Output: `NEGATIVE_REJECTED: below a=1/4 at (a=1/10, v=1/20) P1=-82951/3200000 < 0 and R_hi(5/2; 1/10, 20) < 0`

## 2. Lean 4 Formalization (`verification/Kopp6DPerpetualPoints.lean`)
- File SHA-256 (byte-identical to v1.0.0): `8263923e2404c566583ba524c7ce79ea20268215dab8a61d4a99a31659d537ad`
- Pure-`Init` Lean 4 formalization (zero external dependencies, zero `sorryAx`, zero `native_decide`) included for independent kernel verification.

## 3. PDF Build Record (`paper/main.pdf`)
- Tool: `pdflatex` (3-pass build, 0 warnings, 0 overfull/underfull hboxes)
- Producer: `pdfTeX-1.40.24`
- CreationDate: `Thu Dec 24 21:04:08 2026 UTC`
- Pages: `9` (A4)
- Byte size: `342488` bytes
- SHA-256: `5556090507d6b7a05644e937782422e10c5780da2881086a35b0af345945a3c5`

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25652560
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
