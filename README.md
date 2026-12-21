**English**　/　[简体中文](README.zh.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.svg">
  <img width="100%" src="assets/cover.svg" alt="Zhen Wang · Vizing · A proper seven-colouring of the edges of K7,7">
</picture>

[![R208 preprint](assets/paper.svg)](paper/MAIN7_R208_preprint.pdf) [![Lean 4.34.0-rc1](assets/lean.svg)](lean-toolchain) [![Frozen R162 verification](assets/r162.svg)](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/actions/runs/47845982944) [![Code only · Apache-2.0](assets/license.svg)](NOTICE)

# The Vizing average degree conjecture for maximum degree seven

**Zhen Wang (王震)** · [w1957474816@gmail.com](mailto:w1957474816@gmail.com)

School of Mathematics, China University of Mining and Technology, Xuzhou, China

[Read the R208 preprint](paper/MAIN7_R208_preprint.pdf) · [Inspect the Lean theorem](Main7A2/Lean1R143FinalCertified.lean) · [Reproduce R162](#reproduce-the-frozen-proof) · [Cite this work](#citation-and-licensing) · [Other mathematics projects](https://github.com/Yichenyu19/math)

## In 30 seconds

How few edges can a graph have if seven colours fall just short, yet deleting **any one edge** makes seven colours enough? For the graphs below, the answer is at least three times the number of vertices plus two.

## The theorem

Let $G$ be a finite simple connected graph of maximum degree seven. Suppose $G$ has no proper edge colouring with seven colours, but deleting any edge makes such a colouring possible. Then

$$
|E(G)|\ge 3|V(G)|+2,\qquad \overline d(G)\ge 6+\frac{4}{|V(G)|}.
$$

The conjectured inequality $2|E(G)|\ge 6|V(G)|+3$ is equivalent to the edge bound by parity. The theorem concerns maximum degree seven only.

## The proof in three minutes

Write $n$ for the number of vertices and $m$ for the number of edges. The known average-degree bound of six gives $2m-6n\ge0$. A counterexample could have excess **0 or 2** only. The argument redistributes charge to restrict the local degree patterns, then uses recolouring, neighbour counts and matchings to exclude both possibilities.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/swap-dark.svg">
  <img width="100%" src="assets/swap.svg" alt="An alternating two-colour path before and after interchanging the two colours">
</picture>

*On an isolated alternating path, exchanging the two colours preserves properness. This illustrates one move. The cover shows a seven-colourable complete bipartite graph, not a critical graph. [Figure construction](tools/figures.py).*

## Which version should I use?

| Resource | What it establishes |
| --- | --- |
| **[R208 manuscript](paper/README.md)** · [PDF](paper/MAIN7_R208_preprint.pdf) · [TeX](paper/MAIN7_R208_preprint.tex) | Theorem 1.1 and its paper argument. The preprint has 149 pages, including appendices and references. External peer review and priority remain unestablished. |
| **[Compact reading edition](paper/compact-reading-edition/README.md)** · [English PDF](paper/compact-reading-edition/vizing-average-degree-maximum-degree-seven-en-2026-12-12.pdf) · [中文 PDF](paper/compact-reading-edition/vizing-average-degree-maximum-degree-seven-zh-2026-12-12.pdf) | A short reader-friendly version dated 12 December 2026. It is historical reading material, not the R208 manuscript or R162 Lean source. |
| **[R162 formal proof](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/tree/8660a31d52ecf92c244337e878777f5004c37004)** · [Entry point](Verify.lean) | The Lean statement `Main7A2.Lean1R143.main7_verified` derives the edge bound from [`Main7.SevenCritical`](Main7/Critical.lean). |
| **[GitHub Actions run 47845982944](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/actions/runs/47845982944)** · [Verification record](VERIFICATION.md) | On 7 December 2026 the hosted runner rebuilt the frozen R162 sources and checked the release wrapper at trust zero. This run predates R208 and later documentation changes. |
| [Archived R92 draft](paper/archive/R92/) · [Historical records](audit/) | Earlier versions retained for provenance. Use R208 for the current paper. |

The Lean proof checks the stated theorem. It cannot certify the exposition, originality or peer-review status of the manuscript.

## Reproduce the frozen proof

With Git and [Elan](https://github.com/leanprover/elan) installed, use a separate checkout for R162. That revision predates the [current manuscript](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/blob/439fa2fcbef971837f28a14ec2d9837f8c205801/paper/MAIN7_R208_preprint.pdf).

```sh
git clone https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7.git
cd Vizing-Average-Degree-Delta7
git checkout --detach 8660a31d52ecf92c244337e878777f5004c37004
lake exe cache get
lake build +Main7A2.Lean1R143FinalCertified:olean
lake env lean --trust=0 Verify.lean
```

[Lean 4.34.0-rc1](lean-toolchain) · [Mathlib `3a2e014f23f1bd4a36997bfc2362fea92afd1571`](lake-manifest.json)

Use this specific target. The snapshot contains the import closure of the theorem. [Main7](Main7/) defines the graph and colouring concepts. [Main7A2](Main7A2/) develops the proof. The [source manifest](SOURCE_SHA256.json) covers 1,167 project modules and three dependency files. [BUILD_ORDER.txt](BUILD_ORDER.txt) records their traversal order.

The hosted run started with an empty project cache and reused upstream Mathlib artifacts. Its 4,218 jobs included dependencies. The release wrapper reported only `propext`, `Classical.choice` and `Quot.sound`. [Release checks](PUBLIC_RELEASE_REPORT.md) document the later integrity comparison.

## Citation and licensing

- **Paper** — Zhen Wang, *The Vizing average degree conjecture for maximum degree seven*, R208 preprint, 9 December 2026. [BibTeX](paper/CITATION.bib)
- **Formal proof** — cite R162 and its [frozen commit](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/commit/8660a31d52ecf92c244337e878777f5004c37004). [Software citation](CITATION.cff)

The existing [Apache-2.0 license](LICENSE) covers original Lean proof source and associated build tooling to the extent of the author’s rights. The [NOTICE](NOTICE) excludes manuscripts, including the archive. No separate manuscript license is specified. Third-party licenses remain applicable.

## Feedback

[Report a proof question, possible counterexample, reference, correction or build problem](https://github.com/Yichenyu19/Vizing-Average-Degree-Delta7/issues/new/choose). Please identify the manuscript version or exact commit.

## AI use

ChatGPT (OpenAI) was used in the research and preparation of this manuscript, contributing to mathematical exploration, proof development, computational experiments, Lean formalization, and manuscript drafting and revision. The author takes responsibility for the accuracy and integrity of the final work.
