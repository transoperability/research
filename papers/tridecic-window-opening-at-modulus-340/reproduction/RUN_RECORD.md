# Run Record

- **Version:** 1.0.1
- **Date:** 2026-12-31
- **Verifier:** `verification/verify_mod12157665459056928801_tridecic.py`
- **Verifier SHA-256:** `151532436e395f95e4569374fefdd096b16ff737efea8800f9e39f96b3cf813c`
- **Dual-mode result:** `python3 -I -B` vs `python3 -I -B -O` -> `passed=77 failed=0`, `diff_bytes=0`, stdout SHA-256 `10bc22f0803f053007a2c7ca1c05380c8b40b03b063d4d66f091a798e8f6b65a`
- **Negative control:** `--negative` mutates expected `T[35]` by `+1` -> `passed=76 failed=1`, exit code `1`
- **Invalid argument check:** `--bogus` -> usage message, exit code `2`
- **Typesetting:** `pdflatex` (3 passes), A4, 0 errors, 0 undefined references

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25858047
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 142095 bytes, SHA-256 e200d29f694b6fff7f917b5c0d65cd1f8f5e357ae85272c3446c32713450c3b4. SHA256SUMS lists the deposited bytes.
