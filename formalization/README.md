# Lean verification

For any sequence of finite center sets with each stage-j center at least 2j, Lean gives a finite formula dominating all tents, proves the resulting height changes by at most one per step, and proves the height on each full prescribed plateau is at least j. Verification of the specific centers, orbit construction and logarithmic density separation remain in the paper.

The checked declaration is `ShiftProfile.profile`. [Source](Plateau.lean) · [Pinned CI](../.github/workflows/lean.yml)

```sh
lean -DwarningAsError=true formalization/Plateau.lean
```

CI compares the compiler output with the committed axiom report.
