# Worked geometry and alternate calibration

At level 3 we have D = 2048, t₁ = 1536, t₂ = 3072 and t₃ = 6144.
The centers are t₃ − t₂ = 3072, t₃ − t₁ = 4608 and t₃ = 6144.
Their nearest dyadic distances are 1024, 512 and 2048. Their level-3
plateaus contribute exponent 3 over [s, s + 3].
At the first two canonical gaps u₂ − u₁ = 4 and u₃ − u₁ = 12,
all exponent contributions are zero.

The strong failure extends to each fixed pair of indices i, k.
The canonical index is 2^(j+k+1) + h with h = i − 2^(k+1) fixed.
For all sufficiently high levels ℓ, every center at level ℓ is
farther from every power of two than 2ℓ + |h|.
The supports from the remaining finite set of levels are bounded,
so large j avoid them. Hence for each fixed i and k the canonical
series has a tail consisting entirely of ones.

For an independent route to the orbit property, interpolate σ(0) = 0
and σ(t_j) = j linearly. Successive gaps are nondecreasing and at least
one, so σ is concave and 1-Lipschitz. Its canonical times are exactly
t_j. For j ≥ max(1, i), the profile at i + t_(j+k) − t_k gives
α_(i+t_(j+k)−t_k)^p ≤ 2^(−p(j+k)). The resulting uniform geometric
tail satisfies the original sufficient criterion for σ. The
calibrations σ and ρ differ from log₂ N by bounded amounts, giving
the same sets of positive lower density. See [Theorem 4.1](https://arxiv.org/pdf/2606.10943v1#page=8).
