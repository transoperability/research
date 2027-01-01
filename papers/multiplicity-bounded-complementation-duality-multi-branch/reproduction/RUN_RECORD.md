# Run Record (Version 1.0.6, January 1, 2027)

All entries below correspond directly to the exact packaged files listed in `SHA256SUMS`.

- LaTeX source: `paper/main.tex` (`29446` bytes, SHA-256 `23835003e54b0474fcf1f7e41c854204a7db10067f5923503b7e8808fd94a707`)
- Compiled PDF: `paper/main.pdf` (`109097` bytes, 6 pp., A4 `595.276 x 841.89 pts`, 0 warnings/errors/overfull/underfull, SHA-256 `096e4e67f726548d83df412d9aba3ca4c23f4a297df9dfe2a6e4e6c870f72c0b`)
- `evidence/verify.py` (`12459` bytes, SHA-256 `823730f1f08bb6569b111e7236cddc163b5981bab53701eddf1ddddad3ab0501`):
  - `-I -B -W error` and `-O -I -B -W error`: exit 0, byte-identical stdout, stderr 0 B.
  - Output token: `C_UNITARY_MULTIBRANCH_PASS ast=(0, 0, 0, 0, 0, 0, 0) id_checks=186 full_cases=10 endpoint_cases=[(2, 3, 5, 3, 3), (4, 5, 13, 4, 8), (2, 19, 29, 14, 15)] table_cases=16 nc1=True nc2_val=9 nc3_2b=3_true=2 nc4_q1=(3, 2, 4, 3) oq_m12_q37=(2, 3, 8, 9) m210_c3_f3=49 m210_c4_f4=63 m2310_c234=(62, 97, 131) m30030_c234=(126, 183, 260) m30030_c3_L56=15`
  - `--bogus`: exit 2.
- `evidence/verify_m7.py` (`7103` bytes, SHA-256 `577ec4f8807e41647d07db0f6eaa27feeb4d9c71150e6c03ac2f18d98e1615ae`, tested with `numpy 2.1.3`):
  - `-I -B -W error` and `-O -I -B -W error`: exit 0, byte-identical stdout, stderr 0 B.
  - Output token: `M7_PRIMORIAL_PASS ast=(0, 0, 0, 0, 0, 0, 0) m=510510 submax=(30, 2, 113, 32, 10, 9) rows=[(2, 3483643, 6, 4, 259, 259, 259), (3, 5225471, 2, 2, 389, 389, 389), (4, 6967273, 24, 12, 507, 507, 508), (5, 8709121, 0, 0, 647, 647, 647), (6, 10450943, 2, 2, 773, 773, 773), (7, 12192769, 0, 0, 903, 903, 903), (8, 13934579, 14, 11, 1020, 1020, 1020)]`
  - `--negative` (mutates expected `c=4` value `508 -> 509`): exit 1 (`M7_PRIMORIAL_FAIL`).
  - `--bogus`: exit 2.

## Release build

- Released version: 1.0.6, https://doi.org/10.5281/zenodo.25870222
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 109097 bytes, SHA-256 096e4e67f726548d83df412d9aba3ca4c23f4a297df9dfe2a6e4e6c870f72c0b. SHA256SUMS lists the deposited bytes.
