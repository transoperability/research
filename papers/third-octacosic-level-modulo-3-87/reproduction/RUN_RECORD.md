# Verification Run Record

**Package:** The Third Octacosic Level Modulo 3^87 (v1.0.0, 2026-12-21)

## Dual-Mode Exact Integer and Fraction Verification

Commands executed:
```bash
python3 -I -B verification/verify_mod323257909929174534292273980721360271853387_octacosic.py
python3 -I -B -O verification/verify_mod323257909929174534292273980721360271853387_octacosic.py
```

Result:
- Exit codes: `0 / 0`
- Byte diff between standard and `-O` mode: `0`
- Stdout SHA-256: `4c881a4bb2af3b0ff0c1629448274f812416b6c7cc794306d7bab93b96a30dbd`
- Checks: `PASSED=67 FAILED=0 VERIFY_STATUS=PASS `
- Adversarial mutation tests (`--mutate 1`, `--mutate 2`, `--mutate 3`): `3 / 3` aborted cleanly with exit code `1`.

## LaTeX Build

- `pdflatex` 2-pass build: exit code `0`, `0` errors, `0` Overfull/Underfull boxes.
- Vector figure generated from exact values via `python3 paper/generate_fig.py` (`paper/fig1_octacosic_3p87.pdf`).

## Acknowledgments

The author thanks the authors of the works cited here, whose results this paper builds on.

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25491015
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
