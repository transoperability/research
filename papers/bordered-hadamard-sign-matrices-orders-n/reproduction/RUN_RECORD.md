# RUN_RECORD — Bordered Hadamard Sign Matrices in Orders n = 1 (mod 4) (1.0.3)

- **Prior Release (v1.0.0):** `10.5281/zenodo.25301596` (Concept DOI `10.5281/zenodo.25301595`; Companion $n \equiv 3$ study Concept DOI `10.5281/zenodo.24887370`)
- **Current Build Status:** v1.0.3 (`paper/main.pdf`: **3 pages**, A4, `511,265` bytes, SHA-256 `0556a225b69e56988e95ff19ba4934a3279b6885736d58f05d6e4bf8d6b880c8`, 0 warnings, 0 overfull/underfull hboxes, 0 undefined references)
- **LaTeX Engine:** `pdflatex`, 3-pass build
- **Deterministic Verifier:** `python3 -I -S -B -W error verification/verify_bordered_hadamard_barba.py` and `-I -S -B -O -W error` produced 0-byte diff (`rc=0/0`, empty stderr, AST `floats=0, float_calls=0, asserts=0, divs=0`, read-only with no disk writes; stdout SHA-256 `5c703d69785f5da9f84c92cb99512e25ee98d217eb6e6ebe9e3e0cee2e6b90e2`):
  `VERIFICATION_OK: n in {5, 9, 13, 17} exhaustive mod-4, L1, Bareiss canonical witnesses, fixed4=16 fixed8=256 fixed16=51200 neg_ctrl=2 ce16_abs_det=19327352832 ce16_fp=True passed.`
- **Negative Control CLI Check:** `python3 -I -S -B -W error verification/verify_bordered_hadamard_barba.py --negative` exited with code `1` as expected.
- **Clean-Room Replay:** Verified with `sha256sum -c SHA256SUMS` (8/8 OK), strict dual-mode verifier, negative control CLI check, and zero-leak scan.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25617535
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
