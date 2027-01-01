# Build and Verification Record (v1.0.2)

- Manuscript PDF: `pqd_counterfactual_bandits_1.0.2.pdf`
- Build tool: `pdflatex` (3-pass deterministic build, `SOURCE_DATE_EPOCH=1798761600`, `FORCE_SOURCE_DATE=1`, two independent runs matched byte-for-byte, 0 overfull hboxes, 0 undefined references)
- Page count: `7` (A4)
- PDF byte size: `458450`
- PDF SHA-256: `dd605f896729c7479ba6a76a9aa24cdbee2b7c02d3e6a39f2c7c00a2ed4bbe76`
- Verifier: `verify_zecchin_simeone_2612_48563.py`
- Verifier AST check: `floats=0, asserts=0, truedivs=0`, imports=`['sys']`
- Verifier modes: `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error` (exit `0`, empty stderr, identical stdout `1370` bytes, SHA-256 `9222202f63cf06ea58ea4da5f9d92bed8eb01952599b7c4f4a7f27d1d5b559ed`)
- Negative controls: `--negative 1..4` all exit `1`; `--bogus` and invalid `--negative` exit `2`.
- Prior released versions: v1.0.0 (`https://doi.org/10.5281/zenodo.25844692`), v1.0.1 (`https://doi.org/10.5281/zenodo.25855103`); Concept DOI `https://doi.org/10.5281/zenodo.25844691`.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25855897
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file pqd_counterfactual_bandits_1.0.2.pdf was typeset again with its DOI: 140943 bytes, SHA-256 dd605f896729c7479ba6a76a9aa24cdbee2b7c02d3e6a39f2c7c00a2ed4bbe76. SHA256SUMS lists the deposited bytes.
