# Scope of the overlap checks

The packing bound gives loss at least 2 for any set of 21 words. The catalogue of 20-word packings has 1,180 single-point extensions, of which 16 attain 2.

The 14 shards whose declared opposite-layer intervals contain 21 comprise 3,335,610 LP records and 231 direct certificates. The LP check uses μ₉(21) = 2. No multiplier uses the affected support row and all of the LP bounds hold. The direct certificates use the checks specified in [the trust base](../TRUST_BASE.md).

Comparing the profile enumerator at floors 2 and 3 gives identical candidate sets for (53,33), (51,47), (52,39), (52,40), (51,48) and (53,34). The counts in order are 952, 470, 673, 833, 559 and 1,178. The comparison is specific to this enumeration route.

For the 25 distinct acceptance routes, both floors give the same 71,755 rows, including the directional and contact bounds. The table hashes agree with the recorded references.

The archive index and interval checks cover the stated shard ranges. Full dependency replay also requires the profile enumeration, short exclusions, catalogue pruning and final joins of each affected route. This record does not include that full dependency replay.

Source files and their SHA-256 digests

- TRIPLE_V02_ALL14_20261126.jsonl: 3eea69906916d11480a223ebdb35b633adfb6fb90eedf4da10f64ac7af12ce73
- TRIPLE_MU21_REPAIR_20261126.jsonl: 4ab697e903823436deb6d34a3b29afa9bd22592b8fdfdf5063164a092e32f3d6
- DEPENDENCY_CLOSURE_449.tsv: 8893696029478b1249bebf3e340058336acd3475f07f5ee80685929c5b0dac6c
- verify_coverage.py: ea19807f5df629f9cd4a071b7c88956551d872e26ad8c123160eef18c076e413
- FINAL_PROFILE_LINK.log: b65d50c55d3ae8353cda0243bff78b2bccf1c2d4f8d10163c638ce19ce846bf0
- overlap-profile-replay.log: 54310ba3d58f2e54f9d0b4ed7c738b95bc2a7e1e0319f202db37f23754670f20
