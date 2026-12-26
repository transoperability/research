# Minimum projection fibers and teaching obstructions on at most eight coordinates

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper.
- `certificates/REPORT.md`
- `certificates/cert_24_n4.lrat.gz`
- `certificates/cert_24_n5.lrat.gz`
- `certificates/cert_24_n6.lrat.gz`
- `certificates/cert_24_n7.lrat.gz`
- `certificates/cert_24_n8.lrat.gz`
- `certificates/cert_36_n4.lrat.gz`
- `certificates/cert_36_n5.lrat.gz`
- `certificates/cert_36_n6.lrat.gz`
- `certificates/cert_36_n7.lrat.gz`
- `certificates/cert_36_n8.lrat.gz`
- `raw/SPEC_MAPPING.txt`
- `verification/RtdVcd2FiberSymmetry.lean`
- `verification/verify_rtd_vcd2.py`
- `witnesses/witnesses_rtd_vcd2.json`

## Replay

Run from this folder:

- `lean -DwarningAsError=true verification/RtdVcd2FiberSymmetry.lean`
- `python3 -I -B verification/verify_rtd_vcd2.py`
