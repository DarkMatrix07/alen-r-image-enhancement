# ALEN Methodology and Code Alignment

Base paper: **ALEN: a dual-approach for uniform and non-uniform low-light image enhancement**

Journal: **Multimedia Systems**, Springer, 2025

Official code folder: `Base_Code/ALEN_original`

## Alignment Summary

| Paper methodology component | Code module used | Verification |
|---|---|---|
| Input low-light image handling | `inference.py`, `DatasetEvaluation`, `RGBTargetDataset`, `HSVTargetDataset` | Images are loaded from `1_Input` using PIL/OpenCV and converted to tensors for RGB and HSV processing. |
| Swin Light-Classification Transformer (SLCformer) for illumination categorization | `Networks/SLCformer.py`; loaded as `Classification()` in `inference.py` | `CLASSIFICATION.pt` is loaded and the predicted class selects local or global enhancement in `Enhance(...)`. |
| Local luminance enhancement for non-uniform low-light images | `Networks/SCNet.py`; loaded as `LocalEnhancement()` in `inference.py` | When the classifier predicts the local path, the V channel is enhanced by `modelValL`. |
| Global enhancement for uniformly dark images | `Networks/GE.py`; loaded as `GlobalEnhancement()` in `inference.py` | When the classifier predicts the global path, the full HSV tensor is enhanced by `modelValG`. |
| Color enhancement for color fidelity | `Networks/MCNet.py`; loaded as `ColorEnhancement()` in `inference.py` | `modelColor` is applied and fused with the luminance/global enhancement output. |
| RGB/HSV color-space conversion | `ColorSpace/color_torch.py` and `ColorSpace/colorSpace.py` | The inference pipeline converts RGB input to HSV, processes luminance/value, and converts back for saving. |
| Output generation | `inference.py` output loop | Enhanced images are saved as PNG files in `2_Output`, then collected in `Results/baseline_alen`. |

## Baseline Verification

The official pretrained weights are present in `Base_Code/ALEN_original/Models`:

- `CLASSIFICATION.pt`
- `COLOR.pt`
- `GLOBAL.pt`
- `LOCAL.pt`

The baseline was executed using the official inference script:

```powershell
cd "E:\DIP Project\Base_Code\ALEN_original"
python inference.py
```

The generated outputs are available in both:

- `Base_Code/ALEN_original/2_Output`
- `Results/baseline_alen`

## Modified Method Boundary

The proposed modification does not alter the ALEN neural network weights or architecture. The baseline remains a direct run of the official ALEN implementation. The modified method is implemented separately as `Modified_Code/alen_r_refinement.py`, making the comparison clear and reproducible.
