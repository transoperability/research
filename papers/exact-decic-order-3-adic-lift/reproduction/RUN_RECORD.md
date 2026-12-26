# Run Record

- **Archive status:** Archived
- **Version:** `1.0.1`
- **Date:** 2026-12-20
- **Modulus:** `3^32 = 1,853,020,188,851,841` (delta `3^29 = 68,630,377,364,883`)
- **Verifier:** `verification/verify_mod1853020188851841_decic.py`
  - Mode A (`python3 -I -B`): `64/64 PASS, 0 FAIL`
  - Mode B (`python3 -I -B -O`): `64/64 PASS, 0 FAIL`
  - Dual-mode byte diff: `0 bytes`
  - Single-mutation suite: `3/3` failed with `rc=1`
- **Typography:** 3-page A4 PDF compiled cleanly with zero overfull/underfull hbox warnings.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25481924
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
