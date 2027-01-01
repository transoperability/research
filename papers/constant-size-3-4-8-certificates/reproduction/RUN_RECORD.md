# Run Record

Date: January 2, 2027 (KST) / January 1–2, 2027 (UTC)
Version: `1.0.5`

## Verification commands and results

1. `python3 -I -S -B -W error checks/verify_clairvoyant_const_cert.py`
   - Verifier: `checks/verify_clairvoyant_const_cert.py` (unmodified, `13,819` bytes, SHA-256 `3746e6798c62534d9438d6f5e17202c75b31a9676cd622364b0a9bdc9344b8ca`)
   - Exit: `0`, stderr: `0` bytes
   - Digest: `FNV1A_64=df44c887641612c3`
   - Stdout: `824` bytes, SHA-256 `d6a617fd7fbc683afef8c11771595c0a4928f5ff1be4bb2fcffd9bf7100e39cb`
   - Status: `ALL_CHECKS_PASS`
2. `python3 -I -S -B -W error -O checks/verify_clairvoyant_const_cert.py`
   - Exit: `0`, stderr: `0` bytes
   - Diff vs. non-`-O` run: `0` bytes
3. Python negative and invalid-argument tests:
   - `--negative 1`, `--negative 2`, `--negative 3`: each exited `1`.
   - `--bogus`: exited `2`.
4. Independent witness checks:
   - `python3 -I -S -B -W error checks/witnessA_profile.py`: exit `0`.
   - `python3 -I -S -B -W error checks/witnessB_exact.py`: exit `0`.
5. Exact `Fraction` checks for `v1.0.5` changes:
   - Arrival-credit identity on Witness A (`1 -> 2` relay, `lam_a = 3/40`, `d_a = 1/40`, `d_s = 7/40`, `delta = 3/20`, `w_s = 27/40`, `v_s = 3/4`, `V_a = 1/20`): `v_s - d_a = V_a + w_s = 29/40` (erroneous `v_s - d_s = 23/40`).
   - Discriminant parabola `f(d) = 6625*d^2 - 1590*d - 9`: `f(49/200) = -283/320 < 0`, `f(24553/100000) = -376123/80000000 < 0 < 238637/20000000 = f(24554/100000)`.
   - Triple-language verifier retains `d_cut = 41/200` to keep Python, C99, and Lean digests synchronized.
6. Lean 4:
   - Lean was not installed in this environment; prior Lean 4.35.0 run is recorded verbatim in `checks/EXPECTED_OUTPUT.txt` (unmodified).
7. Manuscript source and LaTeX compilation (exact shipped bytes listed in `SHA256SUMS`):
   - `clairvoyant_submodular_const_cert.tex`: `38,277` bytes, SHA-256 `ba1547d6a9cb8949bba3d36a49a42e35f5e3660e431baafb76ebaaffd7730e16`
   - `clairvoyant_submodular_const_cert.pdf`: `134,241` bytes, 9 pages, A4 (`595.276 x 841.89 pts`), T1/Latin Modern, 3-pass `pdflatex -interaction=nonstopmode -halt-on-error` (Producer: `pdfTeX-1.40.24`), 0 errors, 0 warnings, 0 overfull boxes, `Author: Henry Chan Jung`, SHA-256 `a9c51fe6379526a73f208ecfe27c48ca03184b2a75af940c0c22b0e1b2c14a53`

## Prior Deposited Version Reference (v1.0.4)

- Zenodo `10.5281/zenodo.25871175` (deposited archive SHA-256 `7197438a574cf2a9e33c19f803c2d9354fd87ff00f231cf587d6efa8fa0fc5c5`, `183,504` bytes):
  - Deposited `clairvoyant_submodular_const_cert.pdf`: `133,074` bytes, 8 pages, A4, PDF 1.5, **XeTeX via Tectonic** (Producer: `xdvipdfmx (0.1)`), CreationDate `2027-01-01 16:17 UTC (2027-01-02 01:17 KST)`, SHA-256 `0d4baae17b5e7cd23d124074639c76c4d0a976b6d0e5b378cf8e2893509eb2ec`
  - Deposited `clairvoyant_submodular_const_cert.tex`: `37,855` bytes, SHA-256 `21fc4b28a8ff8bd8ff171aaacda0a1f87e6907926e1c40373aacc63dc64843ae`

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25873691
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file clairvoyant_submodular_const_cert.pdf was typeset again with its DOI: 134241 bytes, SHA-256 a9c51fe6379526a73f208ecfe27c48ca03184b2a75af940c0c22b0e1b2c14a53. SHA256SUMS lists the deposited bytes.
