# Run Record — Version 1.0.2

## Verifier Replay (Dual-Mode Exact Rational)

- Script: `verification/verify_resolved_arc_spt.py` (byte-identical to Version 1.0.1)
- Script SHA-256: `06fd541aa9834fadd1fd486692055ccc2bb4302c343e0c7a8f67a183577b4885`
- Standard mode: `python3 -I -S -B -W error verification/verify_resolved_arc_spt.py` (exit `0`)
- Optimized mode: `python3 -O -I -S -B -W error verification/verify_resolved_arc_spt.py` (exit `0`)
- Byte-identical stdout SHA-256: `abd629cd45cb4c0970dd91c8802d06d47aeac61187bc380a128f1cfe6b7a02e3`
- Summary line: `RESOLVED_ARC_SPT_VERIFIED_OK reductions=735 det11=28422 neg_controls=3/3`
- Negative-control mode: `python3 -I -S -B -W error verification/verify_resolved_arc_spt.py --negative` (exit `2`, stderr `NEGATIVE_CONTROL_DETECTED: duplicate pair product yields det=0 mod 65537`)

## Manuscript Compilation

- Source: `paper/main.tex`
- Compiler: `pdflatex` (`pdfTeX-1.40.24`), 3 passes (`-interaction=nonstopmode -halt-on-error`)
- Warnings / Overfull / Underfull boxes: `0`
- Output: `paper/main.pdf`
- Pages: `10` (A4)
- Size: `373074 bytes`
- CreationDate: `Thu Dec 24 11:42:20 2026 UTC`
- PDF SHA-256: `5d8f946cffcfb2e004d00031e5a3e7b82d3bc6e614b89a9b298087303155325b`

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25614292
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
