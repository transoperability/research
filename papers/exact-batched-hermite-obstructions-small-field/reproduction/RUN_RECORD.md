# RUN_RECORD (v1.0.3)

- **Concept DOI:** `10.5281/zenodo.25289027`
- **Previous public version (1.0.2):** `10.5281/zenodo.25615288`
- **Prior version (1.0.1):** `10.5281/zenodo.25547295`
- **Prior version (1.0.0):** `10.5281/zenodo.25289028`
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Revision basis:** Post-release review of version 1.0.2 (`doi:10.5281/zenodo.25615288`)

## Verification Summary (v1.0.3)
- **Verifier (`verify.py`):** SHA-256 `83db5051d9c22d1ca7b3c69fe645dc5cf0942193bb7eaa534fe041005d6b354e` (unchanged byte-for-byte from v1.0.2; pure Python stdlib, integer-only, zero floats, zero asserts, zero divisions).
- **Dual-Mode Replay (`python3 -I -S -B -W error verify.py` vs `-O`):** 0-byte diff, 0 stderr, exit code 0.
- **Replay Output:**
  `BATCHED_HERMITE_PASS baseline_distinct=5824 batched_cases=10 cancel_101=[7, 19] f5_total_collapse=5/5 ring_z15_kernels=3,5 ring_bad=[0, 3, 6, 9, 12] het_f7_max=1 lift_p5_bad=[0, 3] positive_controls=5 negative_controls=4 sharpness=2`
- **Negative-Control Mode (`python3 -I -S -B -W error verify.py --negative`):** exit code 1, `STATUS=REJECTED negative_controls=4/4`.
- **Unknown Flag Check (`python3 -I -S -B -W error verify.py --bogus`):** exit code 2.
- **LaTeX Build (`pdflatex` 3-pass):** 5 pages, `paper/main.pdf` SHA-256 `9b20a86766c6e43d89b82c600f36d06ea9ff5d51911b31edbc027de956fdea51` (`paper/main.tex` SHA-256 `cddd7d3885aae710eb419167102f8b394493cfec8e214e337fbc208e6ff1df17`), 0 overfull boxes, 0 underfull boxes, 0 undefined references, 0 warnings.

## Prior Version Build Record (v1.0.2)
- **LaTeX Build (candidate, `pdflatex` 3-pass):** 5 pages, `paper/main.pdf` SHA-256 `6e4c1c86bb2a131615ede6e162119b28d5b61240da9e98316f2e4e5bf75b22cb` (`paper/main.tex` SHA-256 `d6543c9f2fb39f424ee3c83327c9ac9dbaeebd24fd7ca2e3db15ffa2b4137a44`), 0 overfull boxes, 0 undefined references, 0 warnings.
- **Released archive (v1.0.2, `doi:10.5281/zenodo.25615288`):** `paper/main.pdf` SHA-256 `09617461f335aa9e4676b982c518bfb62d3d5d8b4e19679ae1bf7cce40a25ee7`, `paper/main.tex` SHA-256 `1860d6ec9149b2bc8bf915fc62ce7d23f1ad6a74cf1899457c0d9dd905158d0b` (DOI line updated at deposit; verifier unchanged).

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25622277
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
