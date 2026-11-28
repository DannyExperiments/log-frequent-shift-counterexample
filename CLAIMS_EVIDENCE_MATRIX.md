# Claims and evidence

| Claim | Evidence |
| --- | --- |
| The source asks whether (4.1) is necessary for general shifts | Carroll–Gilmore, §4, and the pinned Q2645 entry |
| All weights are in [1/2, 2] | The exponent maximum is 1-Lipschitz and E(0) = 0 |
| The shift has the requisite visits for every finite p | Disjoint block coding with geometric bounds and positive type frequency |
| Every term of the series at i = 0, k = 1 is one | Centers lie away from all powers of two by a margin larger than their support widths |
| Finite replay | Exactly evaluated integer geometry and type assignments in verification/src/replay.py |

## Lean verification

For any sequence of finite center sets with each stage-j center at least 2j, Lean gives a finite formula dominating all tents, proves the resulting height changes by at most one per step, and proves the height on each full prescribed plateau is at least j. Verification of the specific centers, orbit construction and logarithmic density separation remain in the paper. [Source and replay](formalization/README.md)
