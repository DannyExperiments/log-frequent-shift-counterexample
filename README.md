# A logarithmically frequent weighted shift without canonical tail summability

[![DOI](visualization/version-doi.svg)](https://doi.org/10.5281/zenodo.24625893)
[![Lean · shift height profile](https://github.com/DannyExperiments/log-frequent-shift-counterexample/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/log-frequent-shift-counterexample/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/log-frequent-shift-counterexample/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/log-frequent-shift-counterexample/actions/workflows/pdf.yml)
[![Replay verification](https://github.com/DannyExperiments/log-frequent-shift-counterexample/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/log-frequent-shift-counterexample/actions/workflows/replay.yml)
[![Repository verification](https://github.com/DannyExperiments/log-frequent-shift-counterexample/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/log-frequent-shift-counterexample/actions/workflows/verify.yml)

A single positive sequence of weights in `[1/2, 2]` gives a unilateral shift that is ρ-frequently hypercyclic on every ℓᵖ, `1 ≤ p < ∞`, for `ρ(t) = log₂(1+t/2)`. Every term of the canonical series at `i = 0, k = 1` equals one. This gives a negative answer to the general necessity question in Carroll and Gilmore, indexed as Q2645. [Original question](https://arxiv.org/pdf/2606.10943v1#page=9)

[Manuscript PDF](paper/manuscript.pdf) · [Full proof](proof/PROBLEM_AND_PROOF.md) · [Worked geometry](proof/SUPPLEMENT.md) · [Offline explorer download](https://raw.githubusercontent.com/DannyExperiments/log-frequent-shift-counterexample/v1.0.0/visualization/construction-explorer.zip)

![Rotating view of the level-three centers at 3072, 4608 and 6144, with powers of two on a second row.](visualization/construction.gif)

At level 3, difference center 4608, equal to t₃ − t₁, is 512 away from the power 4096. The actual hitting time t₃ is 6144. At 4608, the profile can make its reciprocal product at most 1/8 while the canonical gap 4092, just four away from 4096, has reciprocal product one.

[Reproducibility](REPRODUCIBILITY.md) · [Scope](CLAIM_SCOPE_AND_LIMITATIONS.md) · [Literature audit](audits/public_safe_reports/LITERATURE_AUDIT.md) · [AI contributions](AI_DISCLOSURE.md)

## Lean verification

For any sequence of finite center sets with each stage-j center at least 2j, Lean gives a finite formula dominating all tents, proves the resulting height changes by at most one per step, and proves the height on each full prescribed plateau is at least j. Verification of the specific centers, orbit construction and logarithmic density separation remain in the paper. [Source and replay](formalization/README.md)
