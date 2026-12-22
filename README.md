# Minimum lengths for two-node ornaments answering a question of Aceska, Lort, Ripperger and Wilcher

**Authors:** Haobo Ma, Wenlin Zhang

We answer Question 1.10 of Aceska, Lort, Ripperger and Wilcher (arXiv:2611.10196v1, §1.2, p. 4) for two attachment nodes by balancing triangle midpoints. With the base order free, the least common length of p cycles is eight for p = 1, three for positive multiples of four and odd p ≥ 5, and four otherwise. For 2r + 1 triangles with r ≥ 2, the largest possible base order is 3r² − 2. We also determine this maximum for prescribed attachment labels.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25502227](https://doi.org/10.5281/zenodo.25502227)
- Concept DOI: [https://doi.org/10.5281/zenodo.25502226](https://doi.org/10.5281/zenodo.25502226)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [aceska-lort-ripperger-wilcher-two-node-ornaments](https://mathesis-omega-research.apps.chrono-ai.fun/papers/aceska-lort-ripperger-wilcher-two-node-ornaments?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Minimum lengths for two-node ornaments answering a question of Aceska, Lort, Ripperger and Wilcher. Mathesis, version 1. https://doi.org/10.5281/zenodo.25502227

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9674800b0d85f6a1f23e365472c5003b4870eee7/D5/S3/Combinatorics/EdgeLabeling/DDMOGTwoNodeOrnaments.lean) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9674800b0d85f6a1f23e365472c5003b4870eee7/D5/S3/Combinatorics/EdgeLabeling/DDMOGTwoNodeOrnaments.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9674800b0d85f6a1f23e365472c5003b4870eee7/D5/S3/Combinatorics/EdgeLabeling/DDMOGTwoNodeOrnaments.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9674800b0d85f6a1f23e365472c5003b4870eee7/D5/S3/Combinatorics/EdgeLabeling/DDMOGTwoNodeOrnaments.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/9674800b0d85f6a1f23e365472c5003b4870eee7/D5/S3/Combinatorics/EdgeLabeling/DDMOGTwoNodeOrnaments.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
