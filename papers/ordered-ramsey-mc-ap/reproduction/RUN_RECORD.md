# Run record — version 1.0.5, 25 December 2026

Verification of the Version 1.0.5 bundle (`mathematica-ordered-ramsey-mc-ap-1.0.5.zip`).

| Step | Result | Last line |
| --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 13/13 OK; the file set equals the list |
| verification/verify_ordered_ramsey_mc_ap_20261203.py (`-I -B` and `-I -B -O`) | PASS | VERIFIED_MATHEMATICA_ORDERED_RAMSEY_MC_AP checks=22 fails=0 k3_l3=5 k4_l3=7 k3_l4=8 lb_k3_6=OK (byte-identical, stdout SHA-256 `ce7ab776d9eb9037f1964e2250996b6bad879872bf4bb7991ef66ee324c1b699`) |
| verification/verify_ordered_ramsey_mc_ap_v2.py (`-I -B` and `-I -B -O`) | PASS | VERIFIED_MATHEMATICA_ORDERED_RAMSEY_MC_AP_V2 checks=36 fails=0 k3_l3=5 k4_l3=7 k3_l4=8 sols=7,27,12 ub_nodes=142,6141,22869 (byte-identical, stdout SHA-256 `ee3900535f2fb3c5bfcc011081909bcc87a5d3be595d0d27765197eba2995d44`) |
| Unexpected CLI flags (`--negative`, `--bogus`, `-x`, `--help`) | PASS | Both scripts exit with code `2` and print `usage: no arguments` |
| pdflatex paper/main.tex (3 passes) | PASS | Output written on main.pdf (5 pages, 313246 bytes, SHA-256 `4dfeec9d89368d48f5f2b68d40d5f1ed974d9fe2c3a2226421e422ca8a5b889b`) |
| verification/OrderedRamseyMcAp.lean (carried over from v1.0.1, Lean 4.35.0) | CARRIED OVER | 'OrderedRamsey.layer_pigeonhole_l3' depends on axioms: [propext, Quot.sound] |

## Prior release record

- Previous released version: 1.0.4, https://doi.org/10.5281/zenodo.25601793
- Concept DOI: https://doi.org/10.5281/zenodo.24789067
- Lean 4.35.0 was not re-run in the current Python-only environment; `verification/OrderedRamseyMcAp.lean` is unchanged from v1.0.1.

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25628786
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
