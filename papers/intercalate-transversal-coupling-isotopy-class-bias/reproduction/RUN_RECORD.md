# Run Record

## Version
- Version: 1.0.1 (January 1, 2027)
- Prior version: 1.0.0 (`https://doi.org/10.5281/zenodo.25421462`; Concept DOI `https://doi.org/10.5281/zenodo.25421461`)
- Baseline study: Concept DOI `https://doi.org/10.5281/zenodo.24781595` (v1.0.2: `https://doi.org/10.5281/zenodo.24981276`)

## Deterministic Verification
- Script: `verification/verify.py` (SHA-256 `3e6a094f8f0590a8cc179662325cc90d4824eb1ec406dd2606b061fc752d8767`)
- Command 1: `python3 -I -B verification/verify.py` (exit `0`)
- Command 2: `python3 -I -B -O verification/verify.py` (exit `0`)
- Diff: `0` bytes (stdout SHA-256 `68588d38690e72004f8881c97e6c1b579e2c6630cf11e479f7f7f327afd4d6c4`)
- Output: `LATIN_INTERCALATE_PASS n3=2 n4=24 n5=1344 dI4=-2/3 dT4=-2/3 dI5=-75/1001 dT5=225/1001 tv4=1/12 tv5=75/4004 tvFull4=1/6 tvFull5=295/2002 dH=3,8,15 c2P=2/3,5/11,27/53,154/309 tz5=15 tz7=133 witness=OK`
- Negative controls:
  - `--negative-drop-c2` → exit `1`
  - `--negative-flip-dt5` → exit `1`
  - `--negative-wrong-dh` → exit `1`
  - unknown flag → exit `2`

## Deterministic LaTeX Build
- Command: 3-pass `pdflatex` with `SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1`
- Source: `paper/main.tex` (SHA-256 `3f6aa769aba4f6314f65a685b39aa42ded851d91ed331a147583a4e9462edc95`)
- Output: `paper/main.pdf` (5 pages, A4 `595.276 x 841.89 pts`, 92,430 bytes, 0 warnings, 0 overfull/underfull hboxes, SHA-256 `ed8a391dfe8a5262f721178d02151d74fc15daf2bcc1256aa5c489aa0237a457`)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25863185
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 92430 bytes, SHA-256 ed8a391dfe8a5262f721178d02151d74fc15daf2bcc1256aa5c489aa0237a457. SHA256SUMS lists the deposited bytes.
