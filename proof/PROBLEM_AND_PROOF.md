# Q2645: A logarithmically frequent shift without canonical tails

**Theorem.** For the calibration ρ(t)=log₂(1+t/2), there is a positive weight sequence bounded above and away from zero (1/2≤w_n≤2) for a unilateral shift B_w on ℓ^p(ℕ₀) such that for every 1≤p<∞ the shift is ρ-frequently hypercyclic, but its canonical tail condition (4.1) fails. In fact the i=0,k=1 series is infinite, even after deleting any finite prefix.

## Exact source

Tom Carroll and Clifford Gilmore, *ρ-Frequently Hypercyclic Operators*, [arXiv:2606.10943v1](https://arxiv.org/abs/2606.10943v1), 9 June 2026. In [§4, printed and PDF p. 9, after (4.3)](https://arxiv.org/pdf/2606.10943v1#page=9), they say that “the question remains whether the condition (4.1) is necessary for ρ-frequent hypercyclicity of a general weighted backward shift”. [Condition (4.1), printed/PDF p. 8](https://arxiv.org/pdf/2606.10943v1#page=8) requires that, for each i≥0, Σ_(j≥1) α_(i+u_(j+k)−u_k)^p converge uniformly in k≥1. Here u_k=⌊ρ⁻¹(k)⌋, α₀=1, α_n=1/(w₁⋯w_n), B_w e_n=w_n e_(n−1) for n≥1, and B_w e₀=0. Frequent hypercyclicity for ρ means that one vector visits each nonempty open set with positive lower density relative to ρ: liminf as N→∞ of the number of visits through N divided by ρ(N) is positive. [Pinned catalog](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/mathematics/functional-analysis-operator-theory-part-1.md#q2645).

## 1. The weights

The function ρ is increasing, unbounded, concave and vanishes at 0. Its derivative is 1/((t+2)ln 2)<1, and ρ(t)/t is nonincreasing by concavity. It meets Definition 2.1 and u_k=2(2^k−1). Set the actual times to

    t_j=3·2^(j+8),   j≥1.

For each j let S_j consist of t_j and t_j−t_i for 1≤i<j. For an integer n≥0, put

    E(n) = max({0} ∪ {j − dist(n,[s,s+j]) : j≥1, s∈S_j}),
    α_n = 2^(−E(n)),   w_n = α_(n−1)/α_n  (n≥1).

This maximum exists: for fixed n, all large-j centers are ≥(3/2)·2^(j+8), and their contributions are negative. Each term is 1-Lipschitz on the nonnegative integers and so is the maximum. All centers exceed j, so E(0)=0. It follows that 1/2≤w_n≤2, the product of the first n weights is 1/α_n, and α_n≥2^(−n). For each s∈S_j and 0≤h≤j, we have α_(s+h)≤2^(−j).

## 2. Constructing a frequent vector

Fix 1≤p<∞. Choose a dense sequence z^(r), r≥1, of finitely supported vectors (zeros can fill unused positions), such that each z^(r) is supported in {0,...,r−1} and has norm at most r. To obtain one, assign each element of a countable dense set of finitely supported vectors to a new sufficiently large index. Assign type r_j=1+v₂(j) to time t_j, where v₂ counts factors of 2. We have r_j≤j and 2^(r_j)≤2j. Define x by placing the following coordinates in pairwise disjoint blocks, all other coordinates being 0:

    x_(t_j+h) = z_h^(r_j) · α_(t_j+h)/α_h
       for 0≤h<r_j.

Each block has norm at most r_j·2^(r_j−j), using the plateau at s=t_j and α_h≥2^(−h). These bounds are summable, since r_j≤j and 2^(r_j)≤2j; hence x∈ℓ^p. For any m,k≥0, (B_w^m x)_k=α_k x_(k+m)/α_(k+m). At time t_i all earlier blocks are shifted out, and the i-th block becomes exactly z^(r_i). Each block j>i is shifted to start at s=t_j−t_i and has coefficients z_h^(r_j) α_(s+h)/α_h. This s is in S_j, so its norm is at most r_j·2^(r_j−j) again. Consequently

    ||B_w^(t_i)x − z^(r_i)||_p ≤ Σ_(j>i) r_j·2^(r_j−j) → 0.

Every nonempty open set contains a ball about some z^(r), and thus receives every sufficiently late time of type r. Among 1≤j≤J, exactly 2^(−r)J+O(1) indices have r_j=r. Through time N the number of j with t_j≤N is log₂ N+O(1), which is also ρ(N)+O(1). The lower ρ-density of visits is therefore at least 2^(−r)>0. This proves the required frequent hypercyclicity for every p, with the same weight sequence.

## 3. Failure of (4.1)

Put D=2^(j+8). The centers s∈S_j are 3D, (3/2)D (gap j−i=1), or in [9D/4,3D) (gap ≥2). The distance from any center to any positive integer power of 2 (including 2⁰) is at least D/4. If the (j,s) term contributes positively to E(n), then n is within 2j of s. Since 2^(j+6)>2j+4 for all j≥1, there is no positive contribution at any nonnegative integer within 4 of a power of 2. In particular E(u_k)=0 for each k≥1, and E(u_(j+1)−u₁)=E(2^(j+2)−4)=0 for each j≥1.

At i=0,k=1 every summand in (4.1) is therefore 1. Even summability on u_k alone fails. The mechanism does not contradict Theorem 4.2: that theorem assumes all weights at least 1, whereas our α_n recovers to 1 after deep dips and hence cannot be nonincreasing.

## Source and overlap check (28 November 2026)

Checked the exact displayed condition and question in v1, the arXiv version history, and [Gilmore's publications list](https://www.cliffgilmore.com/publications), which still lists this as a preprint. No later edition or journal publication was located. Searched the title and arXiv number with (4.1), uniform convergence, canonical tails, necessity, logarithmic density and counterexample. No matching resolution surfaced. Proposition 4.3 in the source only forces summability along *some* set of positive lower ρ-density, which this example has (the actual times t_j). Theorem 4.2 proves the stronger assertion only with weights ≥1. The Bayart–Ruzsa result discussed on p. 9 treats ordinary frequent hypercyclicity, ρ(t)=t; the logarithmic calibration is not that regime. [Gupta–Mundayadan's q-frequent criterion](https://arxiv.org/abs/1407.7262) is sufficient and uses polynomial scales, not necessity for the canonical exponential sequence. The general familiar orbit-block coding by itself does not address the fixed u_j; the explicit separation from powers of two makes the tails fail. This is a bounded overlap check, not proof of priority or peer review.
