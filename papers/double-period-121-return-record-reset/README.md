# Double Period-121 Return, Largest Certified Reset Width 27, Second-Largest Certified +19 Whiplash, Tenth Pre-Jump Drop, and Crossing Order 3500

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25650922](https://doi.org/10.5281/zenodo.25650922) · [All versions: 10.5281/zenodo.25511506](https://doi.org/10.5281/zenodo.25511506) · [Zenodo record](https://zenodo.org/records/25650922)

**Keywords:** forward differences, exact rational verification, period-121 return, period-145 macro-block, largest certified reset width, whiplash jump, non-monotone pre-jump window, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 3326 to m = 3568, crossing the m = 3500 landmark (at o = 149, m = 3520) and adding ten further recorded jump transition pairs (o = 142, …, 151) covering 151 completed plateaus and the opening of the 152nd across 6 ≤ m ≤ 3568 (intermediate non-jump orders remain Conjecture [conj:inter]). Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, three interior nonpositive probe points in each pre-jump window, an exhaustive interior scan of each reset window encoded in Check 1 (full re-execution pending, below), and sampled next-gap clearance, in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. Four structural milestones appear in the new segment (all widths denote recorded-window widths over 1 ≤ o ≤ 151). First, immediately following the third period-145 macro-block, the staircase executes a double period-121 return: Block 27 (m₁₄₂ − m₁₃₇ = 3350 − 3229 = 121, durations 25, 24⁴, L_(res) = (24, 22, 19, 14, 7)) and Block 28 (m₁₄₇ − m₁₄₂ = 3471 − 3350 = 121, durations 25, 24⁴, L_(res) = (26, 23, 20, 15, 9)), extending the 28-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121⁴ → 145 → 121². Second, Block 28 opens at o = 143 (m = 3375) with L_(res)(143) = 26, tying the prior certified maximum via a +19 whiplash from 7 (the second-largest certified jump among 1 ≤ o ≤ 151, behind +20 at o = 138). Third, Block 29 opens at o = 148 (m = 3496, D₁₄₇ = 25) with the largest certified reset width among the 151 transitions o ≤ 151, L_(res)(148) = 27 (+18 whiplash from 9, tying o = 112). Fourth, the recorded pre-jump window width records its tenth strict −1 drop at o = 151 (m = 3568: 138 → 137). Across the 142-plateau tail 131 ≤ m ≤ 3567 (3437 orders: 113 × 24 + 29 × 25, gcd (3437,142) = 1), the exact reduced mean plateau duration is 3437/142 ≈ 24.204225, the jump density is 142/3437, the slope is 7016/3437 (restoring numerator −3 in slope_(tail) − 247/121 = −3/415877), and the sign-biconditional feedback law (D_(o) = 25 ⇔ ΔL_(res)(o) > 0) holds 142/142 without exception. Checks 3–5 pass 3/3 in dual-mode pure-rational execution and --negative catches the mutated reset bound; the full Check 1–2 sweep (now exhaustive over reset-window interiors) is pending re-execution in this version. The script contains zero floating-point operations and zero assert statements.

Open question. First, does Block 29 close as period-121 or initiate a fourth period-145 macro-block? At o = 151 (m = 3568), L_(res)(151) = 16 sits high. It is comparable to L_(res)(130) = 16, which was followed by the high trough L_(res)(131) = 11, and to L_(res)(135) = 17, which was followed by L_(res)(136) = 12 and the low trough L_(res)(137) = 4; the width alone therefore does not decide where Block 29 ends. Second, across o = 122..148, the maximum certified reset width climbed from 24 to 27. For the tail … Start here. Run verify_h162.py in isolated mode to confirm o = 1, …, 151, then search for m₁₅₂ near m₁₅₁ + 24 = 3592 with k_(pre) = 2(m₁₅₂ − 1) − 10 + 151 and k_(res) = 2m₁₅₂ − 10 + 152.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_double-period-121-return-record-reset.pdf |  | `fa34c28be49a9717248403119d07da8eb76e62336cb01429178fa9ef8de026e3` | [Zenodo](https://zenodo.org/records/25650922/files/Jung_2026_double-period-121-return-record-reset.pdf?download=1) |
| double-period-121-return-record-reset-reproduction-1.0.6.zip |  | `7b5e7466470d2fc948b24f9108171257899ff74f2a772d8628a17bc9d06dcd24` | [Zenodo](https://zenodo.org/records/25650922/files/double-period-121-return-record-reset-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `make_fig1.py`, `verify_h162.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h162.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-26 | [10.5281/zenodo.25650922](https://doi.org/10.5281/zenodo.25650922) |
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25617099](https://doi.org/10.5281/zenodo.25617099) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25606164](https://doi.org/10.5281/zenodo.25606164) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25572727](https://doi.org/10.5281/zenodo.25572727) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25560834](https://doi.org/10.5281/zenodo.25560834) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25544718](https://doi.org/10.5281/zenodo.25544718) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25511507](https://doi.org/10.5281/zenodo.25511507) |

## Cite

```bibtex
@misc{jung25511506,
  author = {Jung, Henry Chan},
  title = {Double Period-121 Return, Largest Certified Reset Width 27, Second-Largest Certified +19 Whiplash, Tenth Pre-Jump Drop, and Crossing Order 3500},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25650922}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
