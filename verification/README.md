# Reproduction

Use Python 3.11 or later from the repository root.

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

Directly diagonalize the three-source Gram matrix, solve for a purity-matched pair and enumerate all words of lengths two, three and five at three spacings. The checks distinguish zero pair information, the exact three-row mass and a bound on full five-letter variation. Enumeration checks the spectral calculation, while the quantum reduction depends on Schur–Weyl symmetry.

## Example output

```text
Gram spectra, pair ambiguity and third-row detection passed.
```

The final digits may vary with the numerical libraries. The script tests finite instances. The [proof](../science/spectral-blocks.md) establishes the quantified result.
