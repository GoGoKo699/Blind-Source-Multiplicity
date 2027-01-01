# Counting sources behind a changing optical transformation

## The two scenes

Each detected photon is an independent draw from an equal-brightness incoherent mixture of pure spatial waveforms. Position is in units where two normalized Gaussian image amplitudes have real overlap exp(−Δ²/8) at distance Δ. For small known h>0 the three-source hypothesis has positions −h,0,h. The two-source hypothesis has positions −s/2,s/2, where s is chosen below. There is no informative intensity or timing difference. We condition on detected photons, with no background or loss record.

A block of k photons shares one arbitrary unknown unitary on its spatial modes. Blocks may have unrelated unitaries. The receiver knows the boundaries and can acquire groups of any requested length k≤b. Equivalently one may use full known blocks of stable length b and subdivide or stop early. No stability is guaranteed across a boundary. The minimax problem is over the scenes and all such transformations, with a common worst-case photon budget. The receiver may store quantum states across blocks and perform arbitrary joint operations. There is no calibrated pilot or external copy of the mode transformation.

Use any fixed common finite mode space containing the signal states, for example the span of all five Gaussian amplitudes at a given h. The proof also applies to the abstract spectral model in dimension at least three, where each scene is embedded with its given spectrum. This freedom is important. Arbitrary mode rotations can erase all geometric alignment except the within-block spectrum. A drifting centroid alone need not do that.

## Matching the purity

The nonzero spectrum of a pure-state mixture is that of its probability-weighted Gram matrix, since the two matrices are the column product and row product of the same amplitude map. Put a=exp(−h²/8), c=exp(−h²/2). The triple's Gram matrix is

```math
\frac13\begin{pmatrix}
1&a&c\\a&1&a\\c&a&1
\end{pmatrix}.
```

Reflection antisymmetry gives p=(1−c)/3. The even sector has trace (2+c)/3 and determinant (1+c−2a²)/9=(1−a²)²/9. Calling its smaller eigenvalue q gives the ordered spectrum and expansions

```math
(1-p-q,p,q),\qquad
p=h^2/6+O(h^4),\qquad q=h^4/144+O(h^6).
```

For purity P equal to the sum of squares of these three probabilities, set s=√(−4 log(2P−1)). This is real for sufficiently small positive h. Indeed the pair eigenvalues are (1±exp(−s²/8))/2. Their squared sum then equals P. Write the pair spectrum as (1−u,u,0), with u the smaller nonzero eigenvalue. With t=p+q,

```math
u(1-u)=t(1-t)+pq,\qquad
u-t=\frac{pq}{1-u-t}=O(pq).
```

Thus merely combining the two small populations gives a close but imperfect match. The small correction is essential for exact two-photon ambiguity.

## Photon cost

With b=1 or 2 no finite total photon budget yields worst-case error strictly below one half. For every integer b≥3 the minimum total detected count for worst-case error at most 1/3 satisfies

```math
N_\star(h,b)=\Theta\left(\max\{q^{-1},(bpq)^{-1}\}\right)
=\Theta\left(\max\{h^{-4},h^{-6}/b\}\right).
```

The constants can be chosen uniformly as h tends to zero, including growing b. The bound applies equally to any fixed target error strictly between zero and one half, with changed constants. The construction uses groups only up to order h⁻². It makes no efficiency claim for laboratory realization of the required collective projection.

## Proof route

[What a scrambled block reveals](spectral-blocks.md) gives the argument. [Prior work](../references/README.md) identifies the tools used. The [finite checks](../verification/README.md) probe the model and its boundary cases.
