# Nearly Gorenstein four-generator semigroups and canonical trace obstructions

**Version:** 1.0.7 (January 1, 2027)
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `www.transoperability.com`)
**Concept DOI:** `10.5281/zenodo.25467718`
**Previous version DOI (v1.0.6):** `10.5281/zenodo.25855074`
**Prior versions:** v1.0.5 (`10.5281/zenodo.25732523`), v1.0.4 (`10.5281/zenodo.25728976`), v1.0.3 (`10.5281/zenodo.25721740`)

## Archive Integrity (this candidate)
- `paper/main.pdf`: `5` pages, A4 (`595.276 x 841.89 pts`), `160269` bytes, SHA-256 `f0e30af1cbd17e5cbbf4119ccbb93175f739a7609d4ffc36ed9c38ccdb1481cf`
- `paper/main.tex`: `31368` bytes, SHA-256 `2c47cdad0f12f140cc4334b998aea46bd8747b5d77ec86b1c97afa4120b94a63`
- `verification/verify_self_w2_p01_oq62.py`: `16050` bytes, SHA-256 `f037bb3244a5c18ee07dda8e36d5afc03841bc5665dae01b1f433a8634534e13`
- `CITATION.cff` — Citation metadata (`version: "1.0.7"`, `type: article`).
- `SHA256SUMS` — SHA-256 checksums for package contents.

## Changelog
### Version 1.0.7 (January 1, 2027)
- Post-release review repair to Open Question 1 (`paper/main.tex`): recorded the even-`d` symmetric counterexample `(c,d,p)=(4,14,4)` (`S=<46,59,60,61>`, `PF(S)={491}`), the off-progression nearly Gorenstein value `(c,d,p)=(4,5,4)` (`S=<19,23,24,25>`, `PF(S)={51,102}`), and proved unconditionally that odd `d >= 3` with `p == c+1 mod d+1` (`p >= 4`) is symmetric.
- Upgraded sufficiency on the odd symmetric locus (`d >= 3` odd, `p == 3 mod d+1`, `r = 0`) in the Abstract, Key idea box, Theorem 1(1), and proof from conjectured to proved unconditionally via the explicit layering over `<a,a+1>` (`q = d+1`, `a = (x-d)/q`, `F = q(a^2 - a - 1 + (q/2)(a+1)) - q + 1`).
- Updated version metadata to `1.0.7` and previous-version DOI to `10.5281/zenodo.25855074` (v1.0.6), and corrected the v1.0.6 Open Question 1 changelog summary.

### Version 1.0.6 (January 1, 2027)
- Added **Gate 11** to `verification/verify_self_w2_p01_oq62.py` verifying Open Question 1 on `x = p*d + c` (`3 <= c <= 8`, `2 <= d <= 10`, `4 <= p <= 60`, `3,078` triples) and rewrote Open Question 1: odd `d >= 3` is symmetric for `p == c+1 mod d+1` (with further nearly Gorenstein values off this progression, e.g. `(c,d,p)=(4,5,4)`), and even `d` is not always non-nearly-Gorenstein (`(c,d,p)=(4,14,4)`). Updated dual-mode result to `11/11 PASS` (`--negative`: `7/11 PASS`, exit code `1`; `--bogus`: exit code `2`).
- Added the exact closed-form separation law `delta(p,d) = j*d*p + d + j - 1 + 1_{r=d}` (`j = floor((r-1)/2)` for odd `d >= 3, r >= 3`; `j = floor(r/2)-1` for even `d >= 4, r >= 4`) to Observation 1, Open Question 3, and **Gate 6** (verified across all `1,653` grid pairs).
- Fixed README version history: separated Version 1.0.5 and Version 1.0.4 entries accurately and corrected the previous-version DOI reference.
- Cited Barucci--Dobbs--Fontana for `sd = t - 1`, pointed the Theorem 1 proof parenthetical to Proposition `prop:d2`, separated Corollary 1(1) unconditional `d = 2` scope from the odd-`d` verified grid, added Crossref DOI `10.1016/j.jpaa.2026.108330` to Stamate--Strazzanti (2026), and added code comments explaining why generator `x` is omitted in `apery_set` and PF maximality checks.

### Version 1.0.5 (December 29, 2026)
- Inserted Proposition `prop:d2` (unconditional closed form for `d = 2`, all `p >= 4`), making Corollary 2(2) unconditional.
- Replaced Theorem 1(1) wording to keep the odd `d >= 3, r = 0` sufficiency statement explicitly scoped inside the theorem sentence.
- Added Gate 10 (`p = 3` boundary, `d = 2..60`, `59` pairs), updating verification counts to `10/10 PASS` (`--negative`: `6/10 PASS`).
- Added the exact zero-trace count (`625/1,653` pairs) in Open Question 2.

### Version 1.0.4 (December 29, 2026)
- Scoped sufficiency for odd `d >= 3`, `r = 0` (`p == 3 mod d+1`) to the verified grid `3 <= d <= 30`, `4 <= p <= 60` (conjectured beyond) in the Abstract, Key idea box, Theorem 1(1), and proof, keeping `d = 2` unconditional for all `p >= 4`.
- Corrected Corollary 2(2) and Figure 1 caption scope.
- Corrected previous-version DOI lineage and removed own-version DOI banner from page 1 of `main.tex`.
- Corrected the shifted-family propagation step (`n -> n + d + 1`, returning at `p -> p + d + 1`) and direction in Section 1 and Open Question 3.
- Added Crossref DOI `10.1007/s00233-021-10205-x` to Herzog--Hibi--Stamate (2021), cited Moscariello--Strazzanti (Definition 1.2, Proposition 1.1) for criterion (1), and completed the Gate 9 truncation argument.

### Version 1.0.3 (editorial review)
- Shortened title to "Nearly Gorenstein four-generator semigroups and canonical trace obstructions", unconditionalized `d = 2` via Herzog--Hibi--Stamate Proposition 1.4, extended Gates 1–6 and 8 to `1,653` pairs, added fail-closed CLI exit code `2`, switched to A4.

### Version 1.0.2 (editorial review)
- Fixed canonical trace criterion sign to `a + (f - f') in S`, added Gate 9 `K + (S - K)` cross-check, relabeled Lemma 1 to Observation 1.

## Verification
```bash
python3 -I -B -W error verification/verify_self_w2_p01_oq62.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq62.py
python3 -I -B -W error verification/verify_self_w2_p01_oq62.py --negative
```
Expected stdout SHA-256 (standard & optimized): `93dc7051fbbac67513057b9bc905768fafc54f885f2fb19c5ec50ed8393e72c8`
Summary: `SUMMARY: 11/11 PASS (neg=False)` (`--negative`: `SUMMARY: 7/11 PASS (neg=True)`, exit `1`; `--bogus`: exit `2`).

Concept record (all versions): https://doi.org/10.5281/zenodo.25467718

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858598

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 160269 bytes, SHA-256 f0e30af1cbd17e5cbbf4119ccbb93175f739a7609d4ffc36ed9c38ccdb1481cf. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
