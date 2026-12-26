# Run record — version 1.0.0, 15 December 2026

Fresh unpack of `paley-fano-depth1-threshold-1.0.0.zip` into an empty directory.

| Step | Result | Details |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 6/6 OK; root manifest covers all non-manifest files (0 unmanifested) |
| `python3 -I -B verification/verify_paley_fano_threshold.py` | PASS | `PALEY_FANO_THRESHOLD_PASS ... aut_qr7=21 n7_c3=6/6_iso_qr7 n7_sep=0 n8_attach_checked=576 n8_unique_sep=1(QR7_hat) labeled_ori=1920 fiber=256 labeled_frames=491520 nc1_sink_del=7/7 nc2_arc_rev=21/21 n9_10_realized=OK` |
| `python3 -I -B -O verification/verify_paley_fano_threshold.py` | PASS | 0-byte diff vs `-I -B`; explicit runtime checks active under `-O` |
| `pdflatex main.tex` (3 passes) | PASS | 0 warnings, 0 overfulls, 0 non-zero link borders; standalone PDF byte-identical to `paper/main.pdf` |
| Lean 4 formalization | NOT CLAIMED | No Lean 4 file is included or claimed in this release |
