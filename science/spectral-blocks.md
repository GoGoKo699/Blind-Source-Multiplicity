# What a scrambled block reveals

## Reduce the lower bound to a classical shape law

Choose a separate Haar-random unitary at every block, independent of the scene and of previous draws. A receiver working uniformly over all transformations must also work under this prior. For k copies, the Schur–Weyl decomposition splits the tensor power into sectors indexed by integer partitions λ of k. Each sector is a tensor product of an irreducible unitary representation and its permutation multiplicity space. The tensor-power state commutes with permutations. Haar averaging additionally makes it commute with every common unitary. The joint commutant consists of scalars on each sector. Thus the averaged state is a mixture of normalized sector projectors with scene-dependent weights.

A simulator may draw the sector label and supply its normalized projector state, which depends on dimension and k but is independent of the scene. This shows why keeping quantum memory across blocks cannot improve on the classical label experiment under this prior. In the direct construction one measures the sector by weak Schur sampling. Its probabilities depend only on the spectrum, for **each** unknown unitary without averaging.

For k=1 there is only one sector. For k=2 the symmetric and antisymmetric projectors are half the identity plus or minus half the swap. Their probabilities are (1±P)/2, the same under both scenes. All such averaged experiments coincide even after arbitrarily many groups. With a fair prior the error is at least one half, and a fair guess attains it in the minimax problem. This impossibility does not assert that the two known-frame density matrices coincide.

## The word representation

We use the Schur sampling identity and the Robinson–Schensted–Knuth correspondence as in O'Donnell and Wright, linked in the [source notes](../references/README.md). For a spectrum vector, draw k independent ordered letters with those probabilities. Insert each letter into the first row, displacing the first strictly larger letter into the next row and continuing, or appending if no larger letter exists. The final diagram shape has the weak Schur law. Equivalently the probability of λ equals the dimension of its permutation representation times the Schur polynomial of λ evaluated on the spectrum. Indeed words of a fixed shape correspond to a semistandard tableau, which records the letter multiplicities, and a standard tableau, which gives the multiplicity factor. The number of rows equals the longest strictly decreasing subsequence length.

This word experiment is a calculation of probabilities. It does not assume that the receiver knows the eigenvectors or can sample eigenvalue labels physically.

## Two bounds on the whole observation

Couple the triple word, with letters 1,2,3, to a binary word by turning every 3 into 2. The resulting letter probabilities are (1−t,t). If the original word contains no 3 there is no change. If it contains no 2, the substitution preserves every order comparison on the observed alphabet, hence the complete shape. A change therefore requires a 2 and a 3 at distinct positions. The probability is at most k(k−1)pq by a union bound. It is also at most kq by counting just the occurrences of 3.

Next couple the binary word to the true pair letter probabilities (1−u,u) with independent maximal couplings. The chance of any alteration is at most k times the absolute difference of u and t, at most a constant times kpq. Since total variation is bounded by mismatch probability, the two true shape laws obey

```math
\mathrm{TV}_k\le C\min\{kq,k^2pq\}.
```

The bound concerns the entire partition, including diagrams with only two rows. Bounding just the chance of a third row would leave open extra information in the other outcomes.

For predetermined block sizes summing to N, couple the labels block by block. The chance of a difference is at most C times the smaller of Nq and Nbpq, using the upper bound b on each size. The same argument covers choosing the next block size from earlier measurements, provided the size is fixed before taking that block. Until a label mismatch, the simulated quantum inputs and the receiver's history can be identical. Alternatively, if the experiment offers a stream in fixed groups of b, grant the complete next group at each boundary up to the total budget, truncating the last group. Arbitrary processing within such a group is already covered by the whole-group state. For either convention a constant advantage demands both Nq and Nbpq bounded away from zero.

## A measurement reaching both rates

Take k equal to the smaller of b and ⌊1/p⌋, at least three for small h. Measure the partition on each disjoint group and report the triple if a diagram has at least three rows. Under the pair hypothesis the rank is two, so this never gives a false positive.

Under the triple hypothesis let ℓ=⌊k/3⌋. A 3 in the first ℓ positions, a 2 in the next ℓ and a 1 in the next ℓ ensure a strictly decreasing subsequence. By independence the probability of this sufficient event is

```math
[1-(1-q)^\ell]\,[1-(1-p)^\ell]\,[1-(p+q)^\ell].
```

Since k≥3 gives ℓ≥k/5, kp≤1 and q≤p, the first two brackets are bounded below by fixed positive multiples of kq and kp. The third stays bounded away from zero. Thus the detection probability per group is at least a constant times k²pq. At k=3 the exact third-row probability is (1−p−q)pq, the probability of the word 321.

Repeat for a sufficiently large constant times 1/(k²pq) independent groups, rounded up. All unitaries give the same probability and the copies are independent, so missing the triple has probability at most 1/3. The total cost is of order 1/(kpq). Using k of order min(b,1/p) proves the assertion. If the available known blocks are longer, they can be partitioned into complete groups with less than a factor-two overhead or used only until the needed photon count.

The transition has a direct interpretation. With short stability, a rare third-mode photon must share a group with a middle-mode photon to reveal the rank. Once a group typically carries a middle-mode photon, waiting for a third-mode event sets the remaining scale.

[Model and theorem](README.md) · [Verification](../verification/README.md)
