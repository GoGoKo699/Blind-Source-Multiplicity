# Reading map

[Worked tutorial](tutorial.md) · [Scientific statement](../science/README.md)

## Source bridge

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 prepublication draft. Sections 2.1.2 and 2.3.1 introduce density operators and measurement effects, and §3.1.1 relates two-state discrimination to trace distance. Here the averaged block becomes a mixture of orthogonal projector states, so the distance becomes the total variation of their weights. The representation-theoretic input for those weights comes from the primary source in the proof.

The first 12 steps connect the physical inputs with the mathematical question. The remaining 18 follow the proof from its local mechanism to the complete operational claim. Read each stage in order. Each row builds on the preceding step unless another dependency is named.

## Background

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M01 | What does incoherence mean? | Combine rays as a probability mixture of projectors. | [§2.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M02 | How is brightness specified? | Use equal weights in each scene and condition on photon count. | [Model](../science/README.md) |
| M03 | Which geometry is retained? | Translate a Gaussian spacing into a pairwise overlap. | [Model](../science/README.md) |
| M04 | Why use a Gram matrix? | Match the nonzero spectra of the two amplitude products. | [Model](../science/README.md) |
| M05 | Which mode is odd? | Find the antisymmetric direction of the three-source matrix. | [Model](../science/README.md) |
| M06 | Why is the remaining mode rarer? | Use the even determinant and a large leading eigenvalue. | [Model](../science/README.md) |
| M07 | What does purity sum? | Relate it to the squared eigenvalues. | [Model](../science/README.md) |
| M08 | How is the comparison pair chosen? | Invert its overlap to match purity exactly. | [Model](../science/README.md) |
| M09 | What is shared within a block? | Apply one unitary to every spatial mode copy. | [Model](../science/README.md) |
| M10 | Why do known boundaries matter? | Separate a stability guarantee from arbitrary per-photon drift. | [Model](../science/README.md) |
| M11 | What can any binary receiver do? | Bound its advantage using trace distance. | [§3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M12 | What is charged? | Count all photons including those retained in quantum memory. | [Model](../science/README.md) |

## Research argument

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M13 | Why introduce random frames? | Turn uniform performance into a lower-bound experiment. | [Reduction](../science/spectral-blocks.md) |
| M14 | Which symmetries remain? | Use both common rotations and copy permutations. | [Reduction](../science/spectral-blocks.md) |
| M15 | Why is the diagram sufficient? | Factor the averaged state into labels and fixed conditional states. | [Reduction](../science/spectral-blocks.md) |
| M16 | Why do pairs fail? | Evaluate the swap expectation under both hypotheses. | [Reduction](../science/spectral-blocks.md) |
| M17 | What does weak sampling measure? | Read sector labels while leaving the within-sector basis unspecified. | [Reduction](../science/spectral-blocks.md) |
| M18 | How can a random word compute a quantum probability? | Connect multiplicities and the Schur polynomial. | [Words](../science/spectral-blocks.md) |
| M19 | Which ordering matters? | Bump the first strictly larger letter in each row. | [Words](../science/spectral-blocks.md) |
| M20 | How is rank revealed? | Identify a strictly decreasing subsequence of length three. | [Words](../science/spectral-blocks.md) |
| M21 | When can the third letter be hidden? | Merge it with the second on an order-preserving subalphabet. | [Bounds](../science/spectral-blocks.md) |
| M22 | Why is an exact purity correction necessary? | Include the small change from t to u. | [Bounds](../science/spectral-blocks.md) |
| M23 | What constrains all two-row outcomes? | Couple the complete shapes before selecting any event. | [Bounds](../science/spectral-blocks.md) |
| M24 | How do block costs accumulate? | Use both linear and quadratic bounds on mismatch. | [Bounds](../science/spectral-blocks.md) |
| M25 | Why can memory be included? | Simulate identical sector states until the first mismatched label. | [Bounds](../science/spectral-blocks.md) |
| M26 | Which event guarantees detection? | Put three required letters in ordered disjoint segments. | [Measurement](../science/spectral-blocks.md) |
| M27 | Why truncate the block length? | Choose a group with controlled middle population. | [Measurement](../science/spectral-blocks.md) |
| M28 | How does repetition suppress missed detections? | Multiply failure probabilities for invariant group tests. | [Measurement](../science/spectral-blocks.md) |
| M29 | What sets the crossover? | Identify the stability length where middle-mode occupancy becomes common. | [Measurement](../science/spectral-blocks.md) |
| M30 | Where does the conclusion apply? | Separate arbitrary frame changes from a restricted moving centroid. | [Model](../science/README.md) |
