# Every Detection Count from One to Thirty-One in Two-Plane Lensing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25816132](https://doi.org/10.5281/zenodo.25816132) · [All versions: 10.5281/zenodo.25816131](https://doi.org/10.5281/zenodo.25816131) · [Zenodo record](https://zenodo.org/records/25816132)

**Keywords:** two-plane gravitational lensing, detection counts, magnification flux independence, Galois group, angular separation threshold, connected components, multiplane point-mass lens, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In gravitational lensing, the number of physical images formed by a lens and the number of entries recorded in a detection catalog are distinct quantities. We study both for a fixed rational two-plane (2, 2) point-mass lens and for general positive two-plane point-mass lenses. Using a single strict selection rule—filtering first by magnification flux and then merging retained images into connected components by angular separation—we prove two main results. First, at the rational source w_(*) = i/4000 (and on a dense rational subset of a closed source square around it), all 31 physical image magnifications are linearly independent over ℚ; hence all 2³¹ = 2 147 483 648 subset sums of point-source flux are distinct, and the total unsigned magnification has algebraic degree 158 685 222 960 over ℚ. Second, holding the flux and separation cuts fixed within certified open bands and moving only the source, the detected catalog count realizes every integer from 1 to 31 on open sets of regular sources, certified by 90 ordered witness boxes across 60 source centers (with no monotonicity claimed between samples). We also certify two lists of 31 strict single-rule thresholds on the source square around w_(*), prove generic distinctness of fluxes and distances in every regular chamber of a general two-plane point-mass lens, and establish a two-offset physical-count interval theorem down to the Morse lower bound N₀ = (m + 1)(n + 1) together with a general small-cut interval principle for detected counts.

Open question. Behaviour along general source paths. Our witness table (replay/tracks.csv) certifies every detected count from 1 to 31 at ordered sample centers along w = it, without claiming monotonicity between centers. Determining the exact number of transitions and whether B(λ, δ) is piecewise monotone along general rays or algebraic curves in the source plane remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| every-detection-count-from-one-thirty-reproduction-1.0.0.zip |  | `28a809bcd05d8bd7c74633c3a83e2aeed763fac6b19f56b32c2fc620393c0275` | [Zenodo](https://zenodo.org/records/25816132/files/every-detection-count-from-one-thirty-reproduction-1.0.0.zip?download=1) |
| Jung_2026_every-detection-count-from-one-thirty.pdf |  | `9ae0d5c7eebeb939113c2c7804864a8148da68ecfdf2c8f076be5b1a8e14251b` | [Zenodo](https://zenodo.org/records/25816132/files/Jung_2026_every-detection-count-from-one-thirty.pdf?download=1) |

## Machine check before release

- `arithmetic.py` (-IB, -IBO): `subset fluxes 2147483648 signed degree 528 unsigned degree 158685222960`
- `inside.py` (-IB, -IBO): `< 13994864 *1e-8`
- `rays.py`: `compiled, no output`
- `run_replay.py` (-IB, -IBO): `PASS 90 witness rows match tracks.csv exactly`
- `snapshots.py`: `compiled, no output`
- `tracks.py` (-IB, -IBO): `9600,10000,100000000000,11,1,1`
- `tube.py` (-IB, -IBO): `PASS transported pair and partner exchange`
- `verify_samples.py` (-IB, -IBO): `verify_samples: frames.json (401 recorded frames) is not in this archive; tube.py, witness.py and run_replay.py check th`
- `witness.py` (-IB, -IBO): `PASS 31 flux + 31 separation cuts throughout the square, half-width 1e-9`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25816132](https://doi.org/10.5281/zenodo.25816132) |

## Cite

```bibtex
@misc{jung25816131,
  author = {Jung, Henry Chan},
  title = {Every Detection Count from One to Thirty-One in Two-Plane Lensing},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25816132}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
