# Run Record — Version 1.0.3

## Verifier Replay (Dual-Mode Exact Rational)

- Script: `verification/verify_resolved_arc_spt.py`
- Script SHA-256: `241fafb4df1e90aa51222c56e2f9003ad4656bb44426cbf9d56e2b9cca16c1d3`
- Standard mode: `python3 -I -S -B -W error verification/verify_resolved_arc_spt.py` (exit `0`)
- Optimized mode: `python3 -O -I -S -B -W error verification/verify_resolved_arc_spt.py` (exit `0`)
- Byte-identical stdout SHA-256: `abd629cd45cb4c0970dd91c8802d06d47aeac61187bc380a128f1cfe6b7a02e3`
- Summary line: `RESOLVED_ARC_SPT_VERIFIED_OK reductions=735 det11=28422 neg_controls=3/3`
- Negative-control mode: `python3 -I -S -B -W error verification/verify_resolved_arc_spt.py --negative` (exit `2`, stderr `NEGATIVE_CONTROL_DETECTED: duplicate pair product yields det=0 mod 65537`)
- Unknown-argument rejection: `python3 -I -S -B -W error verification/verify_resolved_arc_spt.py --bogus` (exit `2`, stderr `VERIFY_CLI_ERROR: unknown argument(s): --bogus`)

## Manuscript Compilation

- Source: `paper/main.tex`
- Compiler: `pdflatex` (`pdfTeX-1.40.24`), 3 passes (`-interaction=nonstopmode -halt-on-error`)
- Warnings / Overfull / Underfull boxes: `0`
- Output: `paper/main.pdf`
- Pages: `11` (A4)
- Size: `381681 bytes`
- CreationDate: `Fri Dec 25 02:59:53 2026 UTC`
- PDF SHA-256: `973a665f6c8f24aab7c14b99710468742bef6b1b06c15fad042f9c7130a56321`

## Archive Integrity

- Concept DOI: `https://doi.org/10.5281/zenodo.25528016`
- Previous version (1.0.2): `https://doi.org/10.5281/zenodo.25614292`
- Internal manifest: `SHA256SUMS.txt` (verified with `sha256sum -c SHA256SUMS.txt` in clean-room replay)

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25650034
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
