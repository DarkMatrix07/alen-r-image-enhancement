# One-Page Modification Summary

Project title: **ALEN-R: Post-Processing Refinement for Adaptive Low-Light Image Enhancement**

Author: **V Lakshmi Srikanth Chowdary (24BCE7021)**

Faculty: **Srinivas Kankanala**

## Base Paper

The selected base paper is **ALEN: a dual-approach for uniform and non-uniform low-light image enhancement**, published in **Multimedia Systems**, Springer, in 2025. The official ALEN code is used as the baseline implementation.

## Baseline Method

The baseline is the official ALEN inference pipeline. ALEN first classifies the image illumination condition and routes the image through local or global enhancement. It also applies a color enhancement network and fuses luminance/color outputs to produce the final enhanced image.

## Proposed Modification: ALEN-R

The modified method keeps the ALEN model unchanged and adds a lightweight refinement stage after the ALEN output. This avoids retraining while still creating a clear baseline-versus-modified comparison.

ALEN-R applies four steps:

1. **Adaptive gamma lift** to brighten very dark regions without changing already brighter images too aggressively.
2. **Conservative LAB-space CLAHE** to improve local contrast while limiting over-enhancement.
3. **Noise-aware denoising** using the estimated residual variation of the grayscale image.
4. **Mild sharpening** to restore visible edge detail after denoising.

## Code Difference

Baseline code:

```text
Base_Code/ALEN_original/inference.py
```

Modified code:

```text
Modified_Code/alen_r_refinement.py
```

The modified code reads the input image, the ALEN baseline output, creates the ALEN-R output, generates a three-column comparison panel, and writes objective image statistics to `Results/comparisons/alen_r_metrics.csv`.

## Results

The comparison panels in `Results/comparisons` show:

- original dark input,
- ALEN baseline output,
- ALEN-R modified output.

Across the five selected DICM test images, ALEN-R increases brightness and contrast compared with the baseline outputs. The improvement is intentionally small and post-processing based, so the base paper implementation remains clearly identifiable.
