# Changelog

## Version 1.0.2 (December 25, 2026)

- **Interpretation & Scope:** Reframed US-site presence strictly as a proxy for (not a determination of) FDAAA 801 applicable-trial status under 42 CFR 11.22(b); replaced `FDAAA-exempt` / `FDAAA zone` labels in Abstract, Table 1, Section 3.1, and Figure 1 caption.
- **Quartet Tail Interpretation:** Clarified that `Pr(D <= 0)` measures sign reversal under within-cell quartet resampling conditional on observed cell counts (not a null-hypothesis test or population inference); defined `d_s` and `mu`, removed `confirmatory`, and added the 1-slot replacement radius justification.
- **Provenance & Honesty:** Documented `enroll = 0` (`1,377` withdrawn rows), `2` `UNKNOWN` sponsor rows, the `97` remaining non-empty `whyStopped` sponsor rows (`FED 26`, `NETWORK 32`, `OTHER_GOV 33`, `INDIV 6`), and stated explicitly that the upstream APIv2 extraction script is not bundled. Reworded `true safety stops` to `classified safety stops` and `removes` to `reclassifies`.
- **Table & Mode Precision:** Defined Modes 1, 3, 6, and 7 explicitly, explained dashes in Table 2, fixed Figure 3 caption, added Non-US Phase 1 (`314/2,378 = 13.2%`) and Non-US NIH Phase 2--4 (`14/14 = 100.0%`) rows to Table 1, unified Section 3 headings as `Regularities 1--4`, and reordered keywords.
- **Verifiers:** Added strict CLI rejection (exit code 2 on unknown arguments) to all three Python scripts and added assertions for the four subcohort Cantelli values (`P2: 1633`, `P3: 9531`, `P4: 29626`, `enroll>=20: 1888`) in `verify_vita54_envelope.py`.
- **Header & Packaging:** Removed broken unminted version-DOI line from page 1, added `www.transoperability.org` alongside `www.transoperability.com`, expanded `README.md` Quick Verification to cover all 5 scripts, omitted `date-released` and unminted version DOI from `CITATION.cff`, and renamed archive directory to `fdaaa-801-reporting-inversion-1.0.2`.

## Version 1.0.1 (December 23, 2026)

- Clarified Section 3.3 COVID-19 denominator (`1,300` of `11,380` Phase 2--3 trials; `1,656` across all four phases) and added `README.md` and `CITATION.cff`.

## Version 1.0.0

- Initial public release (`doi:10.5281/zenodo.25535218`, concept record `doi:10.5281/zenodo.25535217`).
