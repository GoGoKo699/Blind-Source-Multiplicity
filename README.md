# Counting sources behind a changing optical transformation

**Can a receiver count dim incoherent sources when the optical modes keep changing?**

Choose a pair and a triple of equally bright sources with the same single-photon purity. A common but uncalibrated mode transformation acts on each block of photons. Two-photon interference cannot separate these scenes uniformly. A third row in the measured spectral diagram certifies three sources with zero false alarms.

**Two and three closely spaced incoherent sources of matched purity are indistinguishable when an unknown common mode transformation can change every two photons, while blocks of b ≥ 3 photons require order max(h⁻⁴, h⁻⁶/b) photons in total.**

The block boundaries are known and the receiver can obtain groups of up to b photons in a common frame. Here h is the spacing between neighboring members of the triple in Gaussian image units. The h⁻⁴ cost becomes attainable at block lengths of order h⁻². The result counts detected photons with unrestricted collective operations, including across blocks.

## Read and reproduce

- [Model and result](science/README.md) · [What a scrambled block reveals](science/spectral-blocks.md)
- [Worked tutorial](learning/tutorial.md) · [30 milestones and source bridge](learning/README.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Reader guide](llms.txt)

From the repository root with Python 3.11 or later, run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[Expected output and test boundaries](verification/README.md)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
