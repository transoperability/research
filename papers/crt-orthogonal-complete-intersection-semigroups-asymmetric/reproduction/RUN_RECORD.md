# Run Record — Version 1.0.3

- **Date**: 2026-12-23
- **Revision**: `1.0.3` (post-release review revision of `1.0.2`)
- **Previous public version (1.0.2)**: `10.5281/zenodo.25546571`
- **Version 1.0.1**: `10.5281/zenodo.25510603`
- **Version 1.0.0**: `10.5281/zenodo.25446147`
- **This revision DOI**: Zenodo DOI pending (placeholder `10.5281/zenodo.25615265`)
- **Unchanged figure**: `fig_crtbox_frob.pdf` (SHA-256 `89baede3fe4735a649e6fba42fe8ebd921b272eb4ea1cfae5936613fea8c0c8b`)
- **Typesetting**: 3-pass `pdflatex -jobname=crtbox_frob_boundary_1.0.3 main.tex` -> exit `0`, `8/8 pp. A4`, `461,136` bytes, SHA-256 `37ec0dc755e121dc3743c3b0230386ba336dfb8198abe076db40e4f7c61fb9e8`, zero errors, zero warnings, zero overfull/underfull boxes.
- **Verifier**: `verify_crtbox_frob.py` (unchanged byte-for-byte from `1.0.2`, SHA-256 `5a4b277571f748cc3782e2316412e493820f8f1ff6d49c59a5c53bfc6aea4837`). Dual-mode isolated runs (`python3 -I -S -B -W error verify_crtbox_frob.py` and `-I -S -B -O -W error`) both exited `0` with byte-identical stdout (0-byte diff); `--negative` exited `2`.
- **Changes applied**: Section 6 Open Problem (1) revised to remove the vacuous non-coprime leave-one-out GCD phrasing and ask for extensions to arbitrary gluing-tree complete-intersection numerical semigroups that are not CRT-orthogonal ($a_j = c_j \prod_{i \ne j} d_i$). Author URL text shortened to `transoperability.com · .org`; date updated to `Version 1.0.3, December 23, 2026`; pending placeholder and previous public version `1.0.2` (`25546571`) labelled on page 1; placeholder DOI omitted from `CITATION.cff`.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25615265
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
