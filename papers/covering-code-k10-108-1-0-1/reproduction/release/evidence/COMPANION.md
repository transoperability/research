# Detached evidence inventory

The detached inputs are available from the [certificate dataset](https://doi.org/10.5281/zenodo.24640231).

The [cell table](cells.tsv) records the closing route for every required cell. The [acceptance index](ACCEPTANCE_INDEX.json) identifies the 25 procedure-based closure records by source checksum and lists their recorded dependencies. The closure records attest to a procedure involving proof replay and bookkeeping. They do not by themselves prove that the underlying enumeration is complete.

- [Shard index](SHARD_INDEX.json): 449 frozen compressed streams, their file checksums, catalogue ranges and referenced condition-table hashes. Ranges are half-open. [Archive parts](ARCHIVE_PARTS.json) identifies the 70 staged ZIP files by size and checksum. Verify the ZIP before extracting a member, then verify the compressed member against the shard index.
- [Catalogue index](CATALOGUES_VERIFIED.json): 20 original expanded catalogues and their staged archive checksum. The packing hypotheses are in the [supplement](packing-and-profiles.md). The generator and canonicalisation replay, profile coverage tables and complete record conditions are separate from these indexes.
- The [branching index](BRANCHING_INDEX.json) specifies exactly which 627 records at key `(27,30)` have separate branching certificates. The index checker requires these to fill exactly the omitted record IDs described by the shard ranges. Those proofs and the associated case checks are detached. The class-21 proof is included with the class list. The other 79 quotient cases use archived DRAT verification.

The source freeze lists 2,005 entries and has SHA-256 `75a31eeb872341918abcc170ac17207f49d32a08795320487cdcf45c7ed8e130`. This is the digest of the source inventory, before preparing a public distribution. The staged archive set is separate from this ZIP. The sealed replay map is in `REPLAY_MAP_154.tsv`. The detached archive inventory lists the files needed to restore the companion.

The light verifier checks that the cell, catalogue and shard indexes fit together and replays the embedded direct bounds. It does not consume the detached certificates or re-enumerate the packing classes. At full replay, check catalogue completeness and equivalence of representative rules, per-profile coverage and any transfer guards, the 25 closure records, the exact 627 branching proofs, and the shard pairs with `μ₉(21)=2`.

The compact profile join and the packing replay are provided under `added/profile-warp/` and `added/packing-q9/`. The 154-cell replay map identifies the associated proof inputs. The compact join reuses earlier whole-cube and fixed-profile certificate checks. The detached ZIPs themselves are required for full mathematical replays.

The detached inventory extends the original 72-file index to include the two legacy archives and the indexed branching archive. Place all files in the `staged/` directory beside the extracted bundle. Run `python3 -I check_full.py . release/evidence/REPLAY_MAP_154.tsv --strict` from that directory. This checks the detached archive digests and verifies the names of the referenced members against their archives.

The public archive-check index identifies the 25 procedurally closed cells and their source shard intervals. The check summaries use stable labels for independent reviewers. The branch roster uses neutral file names and keeps the original proof bytes and source-roster checksum.
