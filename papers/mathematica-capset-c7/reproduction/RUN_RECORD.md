# Run record — version 1.0.10, 27 December 2026

Fresh clean-room build of `mathematica-capset-c7-1.0.10` (`paper/main.pdf`, 16 pages, A4 `595.276 x 841.89 pts`, 3-pass `pdflatex`).

- Manuscript checks: zero warnings, zero errors, zero overfull boxes; topic keywords precede house keywords; single-URL author block (`www.transoperability.com`); verbatim AI disclosure; Appendix A cites only the nine shipped Python verification scripts and top-level `SHA256SUMS`.
- Exact arithmetic replay: `/usr/bin/python3 -I -B` and `/usr/bin/python3 -I -B -O` on `verification/verify_v108_c7_287_joint_bounds.py` matched with 0-byte diff (`V108_C7_287_JOINT_BOUNDS_VERIFIED n1_0_hull_max_112_108_67=86 n1_0_hull_max_112_107_68=31 n1_0_int_max_112_108_67=85 n4_119_forced_n1=25 sub108=133 slope_108=3441/38 ord_diff_108=-2041119/20767 below_108=13 min_a_ge_109=99 min_a_ge_109_no1=131 neg_ctrls=3`).

## Release build

- Released version: 1.0.10, https://doi.org/10.5281/zenodo.25668510
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
