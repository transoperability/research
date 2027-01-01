# FDAAA 801 Reporting Inversion with Quartet Bounds on 19,734 Trials

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25788688](https://doi.org/10.5281/zenodo.25788688) · [All versions: 10.5281/zenodo.25535217](https://doi.org/10.5281/zenodo.25535217) · [Zenodo record](https://zenodo.org/records/25788688)

**Keywords:** ClinicalTrials.gov registry census, FDAAA 801 results reporting, disclaimer-corrected attrition, sponsor-by-geography interaction, exact integer bounds, quartet envelope tail bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When an interventional drug or biological clinical trial reaches primary completion, does its sponsor post structured summary results on ClinicalTrials.gov—and how sharply does that reporting differ across US-site presence (a proxy for FDAAA 801 jurisdiction) and sponsor class? Using a complete, frozen global registry census of all N = 19,734 interventional DRUG or BIOLOGICAL trials in Phases 1–4 reaching COMPLETED, TERMINATED, or WITHDRAWN status with PrimaryCompletionDate in 2020–2022 (about four or more years before December 2026), this observational study establishes four registry-wide regularities and quantifies the sponsor-by-geography interaction with exact integer bounds; the tail probabilities are conditional on the observed cell counts and measure sign reversal under within-cell quartet resampling, not a null-hypothesis test or population inference. First, among 15,024 completed trials, US-site Phase 2–4 trials exhibit 82.8%–93.8% results posting compared with 26.2% in US Phase 1 and 9.8%–22.5% in non-US Phase 2–4 trials; US-site presence is a proxy for, not a determination of, FDAAA 801 applicable-trial status, which can also arise through an IND/IDE or a US-manufactured exported product; outside the United States, OTHER (university/hospital/non-profit) sponsors drop > 10.9-fold from 90.7% (1,936/2,135) to 8.3% (303/3,644), falling > 4.4-fold below non-US INDUSTRY (37.2%, 665/1,786). Second, the terminated-or-withdrawn share peaks in Phase 2 (30.4%, 2,228/7,320), and sentence-level negation filtering (upstream rule script not bundled separately;) across 4,651 non-empty whyStopped texts reclassifies 54.1% (210/388) of naive safety-keyword matches as negated disclaimers (and 59.8%, 55/92, in Phase 3). Third, across non-COVID Phase 2–3 trials (10,080), oncology (33.4%) and non-randomized/single-arm (31.7%) designs exhibit higher attrition than non-oncology (22.9%) and randomized (23.0%) designs, whereas pediatric-eligible trials exhibit lower attrition (21.7% vs. 27.1%) and biologicals exhibit higher posting (65.9% vs. 55.7%). Fourth, under a four-arm signed quartet contrast across 9,976 completed Phase 2–4 OTHER/INDUSTRY trials, deterministic Fréchet–Hoeffding envelopes, universal Phase-3 stratum positivity (27/27 active strata), and exact truncated-polynomial hypergeometric convolution yield Pr (D ≤ 0) ∈ [3.73196, 3.73197) × 10⁻¹⁵³ under 84-stratum conditioning (and [3.18028, 3.18029) × 10⁻²⁵ in Phase 3 alone), with exact adversarial replacement radii up to t = 240 slots at α = 10⁻⁶. All findings are strictly observational and non-causal.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_fdaaa-801-reporting-inversion-disclaimer-corrected.pdf |  | `87906339ec79402c5b1bd6a2b6259de9aefa02fcf61312169e58adfdb6d09cee` | [Zenodo](https://zenodo.org/records/25788688/files/Jung_2026_fdaaa-801-reporting-inversion-disclaimer-corrected.pdf?download=1) |
| fdaaa-801-reporting-inversion-disclaimer-corrected-reproduction-1.0.5.zip |  | `2b916948c5eec275debb814ecff32fc89176f74c250287f4afa683878ce1aaab` | [Zenodo](https://zenodo.org/records/25788688/files/fdaaa-801-reporting-inversion-disclaimer-corrected-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `Vita54QuartetEnvelope.lean`, `Vita54TrialCensusLaw.lean`, `main.tex`, `verify_vita54.py`, `verify_vita54_c99.c`, `verify_vita54_envelope.py`, `verify_vita54_envelope_c99.c` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Vita54QuartetEnvelope.lean`: `compiled, no output`
- `Vita54TrialCensusLaw.lean`: `VITA54_LEAN4_CERTIFIED_OK`
- `verify_vita54_c99.c` (-O0, -O3): `C_VERIFY_STATUS=PASS fails=0`
- `verify_vita54_envelope_c99.c` (-O0, -O3): `C_V54_ENV_STATUS=PASS total=19734 rr=9976 fails=0`
- `verify_vita54.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS checks=29_29`
- `verify_vita54_envelope.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS fails=0 mode=none`
- `verify_vita54_exact_tail.py` (-ISB, -ISBO): `PY_TAIL_STATUS=PASS fails=0 mode=none`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25788688](https://doi.org/10.5281/zenodo.25788688) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25757215](https://doi.org/10.5281/zenodo.25757215) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25712027](https://doi.org/10.5281/zenodo.25712027) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25643810](https://doi.org/10.5281/zenodo.25643810) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610959](https://doi.org/10.5281/zenodo.25610959) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25535218](https://doi.org/10.5281/zenodo.25535218) |

## Cite

```bibtex
@misc{jung25535217,
  author = {Jung, Henry Chan},
  title = {FDAAA 801 Reporting Inversion with Quartet Bounds on 19,734 Trials},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25788688}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
