# Run Record (Version 1.0.6, January 2, 2027)

- `paper/main.tex`: `33881` bytes, SHA-256 `b3c2d6ac76e5e2d3289a55c52764f37c89847df214a3df6629a384925c8374f5`
- `paper/main.pdf`: `148991` bytes, 8 pp. A4 (`595.276 x 841.89 pts`, `pdflatex` 3 passes, 0 warnings/errors/overfulls), SHA-256 `b0ec1782ea0b632bf67a0418fbba8bad3840e5aea7fbe627b13ded79444fa47d`
- `verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.py`: `17920` bytes, SHA-256 `bd6bfedaf03c772f6727812f3b4f16c3258bf4a10eb3aa64401b1d02ac663e6b`
  - `-I -S -B -W error` and `-I -S -B -O -W error`: exit 0, stderr 0 B, byte-identical stdout, `SUMMARY A=6 B=1 C=18`, `TOTAL_FNV1A_64=9ade8f994151ab94`.
  - `--negative`: exit 1; `--bogus`: exit 2.
- `verification/verify_yu_ge_schwartz_2612_29650_coloring_channels_cut_capacity.c`: `13001` bytes, SHA-256 `4edd1c72776f9fa51c02763187e3daa8c863143d729f8c7d77afd8dfbded13e8`
  - `cc -std=c99 -O3 -Wall -Wextra -Werror`: 0 warnings, exit 0, byte-identical stdout to Python.
- `verification/ip.py`: `1050` bytes, SHA-256 `2b2ba89cd95214d2d9153ef88531c312509dd80d8d6fbcbd53ed33df8fcdad57`
  - `-I -B`: exit 0, `formula mismatches: 0`, confirms `q=20, r=4` value `12.918103`.
- `formal/YuGeSchwartz261229650ColoringChannelsCutCapacity.lean`: `21137` bytes, SHA-256 `27b67d1bf10abd7fb1443696e4f806c8b014b765cdd05a5f6daf7f0e0d5c8ae1`
  - Unchanged; Lean compiler not installed in this build environment (not re-executed).

## Previous released version (1.0.5, DOI 10.5281/zenodo.25773911)

- Deposited `paper/main.tex`: `33347` bytes, SHA-256 `fd74cbccc683e1e27e9ff683c1d709d43d3a7b77883429fd071d20888b735bbf` (prints version DOI `10.5281/zenodo.25773911` on page 1).
- Deposited `paper/main.pdf`: `148352` bytes, SHA-256 `c94e36498b3fa47d09e5452e5d4f867ad884a0bda099b333ed9d414db499f0cc`.

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25872457
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 148991 bytes, SHA-256 b0ec1782ea0b632bf67a0418fbba8bad3840e5aea7fbe627b13ded79444fa47d. SHA256SUMS lists the deposited bytes.
