# Run Record — Third Enneacosic Level Modulo 3^90 (B_19 Promotion, v1.0.2)

- Date: 2026-12-24
- Scope: Revision upgrading the verifier from `build_d(31)` self-comparison to independent Hensel square-root branch comparison `d_exact[k] = ((y[k] - gamma[k]) mod 3^90) / 27`, adding quartic system checks, truncation `v_3` distributions, prior-height layer counts, exact 8-term `Q_3(sigma)^30 mod 3`, `v_3(c_30) = 87`, `B_18` defect `2 * 3^89 mod 3^90`, strict CLI rejection (exit `2`), portable `paper/generate_fig.py`, and self-contained Section 1 definitions in `paper/main.tex`.
- M_Y: 3^90 = 8727963568087712425891397479476727340041449
- M_D: 3^87 = 323257909929174534292273980721360271853387
- Harmonic Engine: B_18 = 3^18 fails mod 3^90 with defect 2 * 3^89; B_19 = 3^19 = 1162261467 is exact mod 3^94 with first defect 2 * 3^94 mod 3^95.
- Verifier: `verification/verify_mod8727963568087712425891397479476727340041449_enneacosic.py`
- Full normal mode (`-I -B`): `RC=0`, `PASSED=100 FAILED=0 VERIFY_STATUS=PASS` (4.682 s)
- Full optimized mode (`-I -B -O`): `RC=0`, `DIFF=0` bytes vs normal mode
- Full stdout SHA-256: `bc2bd6981a8aa15c422248180ad18bbf333d5615e78092f2875f3d71dc9c0cac`
- Fast `--skip-b` mode (`-I -B` and `-I -B -O`): `SKIP_B PASSED=94 FAILED=0 VERIFY_STATUS=PASS`, `DIFF=0` bytes
- Mutation tests: `--skip-b --mutate 1` exit `1` (10 failures); `--skip-b --mutate 2` exit `1` (5 failures); `--mutate 3` exit `1` (2 failures)
- Invalid CLI arg (`--bogus`): exit `2`
- Typesetting: 2-pass `pdflatex` on `paper/main.tex` -> 5 pages A4, 487,841 bytes, 0 errors, 0 undefined references, 0 overfull `\hbox`
- Prior released version: 1.0.1, https://doi.org/10.5281/zenodo.25543013
- Concept DOI: https://doi.org/10.5281/zenodo.25494337

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25622103
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
