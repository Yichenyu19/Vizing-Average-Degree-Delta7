# Release checks for the maximum-degree-seven case

21 December 2026 · [Reader guide](README.md) · [SHA-256 manifest](PUBLIC_SHA256SUMS.txt)

## Frozen formal proof

The [R162 Actions run](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/actions/runs/47845982944) succeeded on [8660a31](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/tree/8660a31d52ecf92c244337e878777f5004c37004). It built the certified import closure and checked the release wrapper at trust zero. This historical run applies to R162. No new hosted theorem build is claimed.

Local verification against [the source list](SOURCE_SHA256.json) matched the lengths and SHA-256 digests of all 1,170 files. The proof directories, [entry point](Verify.lean), toolchain, Lake configuration and workflow are unchanged from that revision. The scan of 1,168 tracked Lean files found no active placeholders, custom axiom declarations or uses of native decision tactics. Comment text is excluded.

## R208 manuscript

The [R208 manuscript](paper/README.md) remains a preprint. The [supplied checksums](paper/SHA256SUMS.txt) matched both files. Three local pdfLaTeX passes with MiKTeX 25.12 and pdfTeX 1.40.28 reproduced the extracted text and the 90 dpi rendering of all 149 pages. Six underfull line warnings occurred. No reference or content mismatch was found. Title, author, affiliation and email were checked. The [R92 archive](paper/archive/) retains its original anonymous draft and metadata.

## Reader-facing changes

The guide distinguishes [R208 BibTeX](paper/CITATION.bib) from the [R162 software citation](CITATION.cff). The latter was validated against CFF 1.2.0. The original [license](LICENSE) and [notice](NOTICE) remain unchanged. Manuscripts are excluded from the software grant. Neither peer review nor priority follows from verification.

The release manifest covers every tracked file except itself. Run `sha256sum -c PUBLIC_SHA256SUMS.txt` with GNU coreutils at the repository root. The original source and manuscript manifests retain their narrower scopes.
## Compact reading editions

Two user-supplied PDFs dated 12 December 2026 were added under `paper/compact-reading-edition/`. The English edition has 14 pages and the Chinese edition has 12 pages. Both state the theorem $|E(G)|\ge3|V(G)|+2$, include Zhen Wang, the China University of Mining and Technology affiliation and the contact email, and are marked as historical compact reading editions. They do not replace R208 or the R162 formal proof.
