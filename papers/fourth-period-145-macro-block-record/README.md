# Fourth Period-145 Macro-Block, Record +22 Whiplash, Thirteenth Pre-Jump Drop, and Crossing Order 4000

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25670663](https://doi.org/10.5281/zenodo.25670663) · [All versions: 10.5281/zenodo.25512305](https://doi.org/10.5281/zenodo.25512305) · [Zenodo record](https://zenodo.org/records/25670663)

**Keywords:** forward differences, exact rational verification, period-145 macro-block, whiplash jump, non-monotone pre-jump window, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 3810 to m = 4052, crossing the m = 4000 landmark (at o = 169, m = 4004) and adding ten jump transition pairs (o = 162, …, 171) whose outer brackets, interior probe points, and sampled next-gap clearance are certified in exact integer arithmetic, extending the transition table to 172 plateaus and 171 jumps across 6 ≤ m ≤ 4052; intermediate non-jump orders remain Conjecture [conj:inter]. Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, interior nonpositive probe points, and sampled next-gap clearance verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. Four structural milestones appear in the new segment. First, as predicted by the high trough L_(res)(157) = 12, Block 31 executes the fourth period-145 macro-block (m₁₆₃ − m₁₅₇ = 3858 − 3713 = 145, durations 25, 24⁵, reset widths (29, 26, 22, 19, 13, 5)), followed immediately by a period-121 return (Block 32: m₁₆₈ − m₁₆₃ = 3979 − 3858 = 121, L_(res) = (27, 24, 20, 16, 8)), extending the 32-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121⁴ → 145 → 121⁴ → 145 → 121. Second, leaving the trough L_(res)(163) = 5 produces an all-time record +22 whiplash at o = 164 (m = 3883: 5 → 27), followed by a +20 whiplash at o = 169 (m = 4004: 8 → 28, tying o = 138). Third, the pre-jump window width records its twelfth and thirteenth strict −1 drops at o = 168 (m = 3979: 145 → 144) and o = 171 (m = 4052: 147 → 146). Fourth, across the 162-plateau tail 131 ≤ m ≤ 4051 (3921 orders: 129 × 24 + 33 × 25, gcd (3921,162) = 3), the exact reduced mean plateau duration is 1307/54 ≈ 24.203704, the jump density is 54/1307, the slope is 2668/1307 (differing from 247/121 by −1/158147), and the sign-biconditional feedback law (D_(o) = 25 ⇔ ΔL_(res)(o) > 0) holds 162/162 without exception. In --quick mode covering the ten new transitions, start boundary m = 6, and all 171-row structural checks, all checks pass 5/5 in dual-mode pure-rational execution with zero floating-point operations and zero assert statements.

Open question. Does o = 174 break the L_(res) = 30 ceiling? Block 33 sits at L_(res)(171) = 21 after opening at 28. When Block 33 closes around o = 173 (m ≈ 4100), the opening of Block 34 at o = 174 will test whether the maximum reset width crosses 30 for the first time.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| fourth-period-145-macro-block-record-reproduction-1.0.1.zip |  | `8899db6ff34bec7c2228b05ee02f88108b9c37d1b8a9be39991895ec2cbf449c` | [Zenodo](https://zenodo.org/records/25670663/files/fourth-period-145-macro-block-record-reproduction-1.0.1.zip?download=1) |
| Jung_2026_fourth-period-145-macro-block-record.pdf |  | `09391b2981bd92e03ad1004162eff4fa2496226079f85c363e524a5df56f5a4a` | [Zenodo](https://zenodo.org/records/25670663/files/Jung_2026_fourth-period-145-macro-block-record.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h164.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h164.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED (cache_entries=2731)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25670663](https://doi.org/10.5281/zenodo.25670663) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25512306](https://doi.org/10.5281/zenodo.25512306) |

## Cite

```bibtex
@misc{jung25512305,
  author = {Jung, Henry Chan},
  title = {Fourth Period-145 Macro-Block, Record +22 Whiplash, Thirteenth Pre-Jump Drop, and Crossing Order 4000},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25670663}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
