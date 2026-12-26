# Run Record

- Version: `1.0.3`
- Date: `2026-12-22`
- Previous version: `1.0.2` (`10.5281/zenodo.25499535`)
- Concept record: `10.5281/zenodo.25309392`
- Point-witness verification: `python3 -I -B evidence/verify.py` and `python3 -I -B -O evidence/verify.py` (0-byte diff; stdout matches `evidence/witnesses.json`, 2,029 bytes)
- Exact polynomial and Sturm check (pure `fractions.Fraction`): verified $c_2(\gamma_2)$ (degree 1, lead $2020$, $c_2(-699) < 0$), $\Delta_3(\gamma_2)$ (cubic sign changes at $-700/-699$, $-5/-3$, and $g / g+10^{-6}$, roots $-699.1146163, -4.2150866, 0.3556021$ for $M_1, M_2$ and $-699.1148429, -3.9528628, 0.4802061$ for $M_3$), Sturm root count $0$ for $\Delta_5(\gamma_2)$ on $[-699, 0.63767]$ ($M_1, M_2$) and $[-699, 0.98279]$ ($M_3$) with $\Delta_5(0) < 0$, and the explicit $y = C^{-1}\mathbf{1}$ formulas across $6$ rational values of $u$ on $(M_2, 0)$.
- LaTeX build: 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (US Letter, 5 pages, 0 warnings, 0 overfull boxes, 0 undefined references).
- Scope note: `evidence/verify.py` and `evidence/witnesses.json` are byte-identical to version `1.0.2`.
- Pre-release hygiene refresh: `evidence/verify.py` updated to read-only comparison against shipped `evidence/witnesses.json` (zero file writes; `script_sha16` = `9071ec6b872f274f`). Dual-mode `python3 -I -B` and `-I -B -O` exit 0 with 0-byte diff.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25554684
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
