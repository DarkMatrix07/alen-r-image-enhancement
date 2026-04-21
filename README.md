# ALEN-R Low-Light Image Enhancement

**Suggested GitHub repository name:** `alen-r-low-light-image-enhancement`

This repository contains a practical implementation and modification study for low-light image enhancement. The base method is the 2025 Springer journal paper **ALEN: a dual-approach for uniform and non-uniform low-light image enhancement**. The modified method, named **ALEN-R**, keeps the original ALEN neural network unchanged and applies a small post-processing refinement to compare baseline and modified results.

The project is prepared to satisfy the faculty submission requirement:

- Base paper from 2025-2026 IEEE/Springer/Elsevier journal.
- Baseline source code and reproduced baseline results.
- Verification that code modules align with the paper methodology.
- Modified code and corresponding modified results.
- One-page document explaining the modification.
- Final report and visual comparison outputs.

## Project Title

**ALEN-R: Post-Processing Refinement for Adaptive Low-Light Image Enhancement**

## Author

**V Lakshmi Srikanth Chowdary (24BCE7021)**

Faculty: **Srinivas Kankanala**

## Base Paper Details

| Field | Details |
|---|---|
| Paper title | ALEN: a dual-approach for uniform and non-uniform low-light image enhancement |
| Publisher | Springer Nature |
| Journal | Multimedia Systems |
| Publication date | 13 May 2025 |
| Volume/article | Volume 31, article 248 (2025) |
| DOI | `10.1007/s00530-025-01812-7` |
| Official article page | https://link.springer.com/article/10.1007/s00530-025-01812-7 |
| Official code repository | https://github.com/xingyumex/ALEN |

This paper fits the required category because it is a **2025 Springer journal article**. The official Springer PDF is subscription-gated from this environment, so this project includes the public author preprint PDF and a metadata note that identifies the official journal version.

Base paper files:

```text
Base_Paper/
  ALEN_author_preprint_arXiv_2407.19708.pdf
  paper_metadata_and_access_note.txt
```

If your faculty specifically requires the official Springer PDF file, download it using college or institutional access from the Springer article page and place it inside `Base_Paper`.

## What This Project Does

The project compares three stages:

1. **Input image:** original dark image.
2. **ALEN baseline:** output from the official ALEN implementation and pretrained weights.
3. **ALEN-R modified output:** ALEN baseline output refined using the proposed post-processing module.

The comparison panels are saved in:

```text
Results/comparisons/
```

Each comparison panel shows:

```text
Input image | ALEN baseline | ALEN-R modified
```

## Why ALEN Was Selected

The initial idea used older low-light enhancement work, but the final faculty requirement clearly asks for a 2025-2026 journal paper only. ALEN was selected because:

- It was published in 2025.
- It is published by Springer in the journal Multimedia Systems.
- It has an official GitHub implementation.
- It includes pretrained weights for practical reproduction.
- Its topic directly matches low-light image enhancement and image processing.
- It supports a clear baseline-versus-modified comparison.

## Baseline Method: ALEN

ALEN is designed for both uniform and non-uniform low-light image enhancement. The baseline implementation uses four main trained components:

| Paper component | Code module | Purpose |
|---|---|---|
| SLCformer classifier | `Networks/SLCformer.py` | Classifies illumination condition and selects local/global path |
| SCNet local enhancement | `Networks/SCNet.py` | Handles non-uniform/local low-light enhancement |
| Global enhancement network | `Networks/GE.py` | Handles uniformly dark images |
| MCNet color enhancement | `Networks/MCNet.py` | Enhances color fidelity |
| RGB/HSV color-space utilities | `ColorSpace/*.py` | Supports luminance and color transformations |

The detailed module verification document is available here:

```text
Docs/alen_methodology_code_alignment.md
```

## Proposed Modification: ALEN-R

ALEN-R is a small refinement stage applied **after** the official ALEN output. The original ALEN architecture and pretrained weights are not changed. This keeps the baseline implementation clean and makes the modification easy to explain.

ALEN-R applies four operations:

1. **Adaptive gamma lift**
   - Brightens darker ALEN outputs.
   - Uses a stronger lift only when the image is still dark.

2. **Conservative LAB-space CLAHE**
   - Improves local contrast.
   - Uses a limited blend to avoid unnatural over-enhancement.

3. **Noise-aware denoising**
   - Estimates residual variation in the grayscale image.
   - Uses that estimate to set denoising strength.

4. **Mild sharpening**
   - Restores edge visibility after denoising.
   - Keeps sharpening intentionally small.

Modified code:

```text
Modified_Code/alen_r_refinement.py
```

One-page modification explanation:

```text
Docs/modification_summary_one_page.md
output/pdf/alen_r_modification_summary.pdf
```

## Folder Structure

```text
E:\DIP Project
|
|-- Base_Paper/
|   |-- ALEN_author_preprint_arXiv_2407.19708.pdf
|   |-- paper_metadata_and_access_note.txt
|
|-- Base_Code/
|   |-- ALEN_original/
|       |-- inference.py
|       |-- README.md
|       |-- 1_Input/
|       |-- 2_Output/
|       |-- ColorSpace/
|       |-- Models/
|       |-- Networks/
|
|-- Data/
|   |-- test_images_dicm_5/
|       |-- dicm_01.jpg
|       |-- dicm_02.jpg
|       |-- dicm_03.jpg
|       |-- dicm_04.jpg
|       |-- dicm_05.jpg
|       |-- sources.txt
|
|-- Docs/
|   |-- alen_methodology_code_alignment.md
|   |-- modification_summary_one_page.md
|   |-- submission_checklist.md
|
|-- Modified_Code/
|   |-- alen_r_refinement.py
|
|-- Results/
|   |-- baseline_alen/
|   |-- modified_alen_r/
|   |-- comparisons/
|
|-- reports/
|   |-- latex/
|       |-- alen_r_low_light_report.tex
|       |-- alen_r_modification_summary.tex
|
|-- output/
|   |-- pdf/
|       |-- alen_r_low_light_report.pdf
|       |-- alen_r_modification_summary.pdf
|
|-- README.md
|-- requirements.txt
```

## Dataset Used

Five dark test images were selected from the DICM low-light test images available in the Zero-DCE repository. They are stored here:

```text
Data/test_images_dicm_5/
```

The source mapping is stored here:

```text
Data/test_images_dicm_5/sources.txt
```

Selected images:

| Local file | Source image |
|---|---|
| `dicm_01.jpg` | Zero-DCE DICM/27.jpg |
| `dicm_02.jpg` | Zero-DCE DICM/18.jpg |
| `dicm_03.jpg` | Zero-DCE DICM/12.jpg |
| `dicm_04.jpg` | Zero-DCE DICM/14.jpg |
| `dicm_05.jpg` | Zero-DCE DICM/08.jpg |

## Requirements

Python dependencies are listed in:

```text
requirements.txt
```

Main packages:

- `opencv-python`
- `numpy`
- `Pillow`
- `tqdm`
- `natsort`
- `scikit-image`
- `torch`
- `torchvision`
- `einops`
- `thop`

Install dependencies:

```powershell
cd "E:\DIP Project"
pip install -r requirements.txt
```

The official ALEN repository originally lists specific package versions. This project was executed successfully in the current environment with the installed Python/PyTorch setup.

## Pretrained Weights

The official ALEN pretrained weights are stored in:

```text
Base_Code/ALEN_original/Models/
```

Required files:

```text
CLASSIFICATION.pt
COLOR.pt
GLOBAL.pt
LOCAL.pt
```

These weights are required for running the official baseline inference script.

## How To Reproduce The Baseline Results

The official ALEN code expects input images in its own `1_Input` folder. The selected five images are already copied there:

```text
Base_Code/ALEN_original/1_Input/
```

Run baseline inference:

```powershell
cd "E:\DIP Project\Base_Code\ALEN_original"
python inference.py
```

The official ALEN outputs are generated in:

```text
Base_Code/ALEN_original/2_Output/
```

The baseline outputs used for comparison are also collected in:

```text
Results/baseline_alen/
```

Expected baseline files:

```text
dicm_01.png
dicm_02.png
dicm_03.png
dicm_04.png
dicm_05.png
```

## How To Reproduce The Modified ALEN-R Results

Run the modified post-processing script from the project root:

```powershell
cd "E:\DIP Project"
python Modified_Code\alen_r_refinement.py
```

This script reads:

```text
Data/test_images_dicm_5/
Results/baseline_alen/
```

It writes:

```text
Results/modified_alen_r/
Results/comparisons/
```

Generated modified output files:

```text
Results/modified_alen_r/dicm_01_alen_r.png
Results/modified_alen_r/dicm_02_alen_r.png
Results/modified_alen_r/dicm_03_alen_r.png
Results/modified_alen_r/dicm_04_alen_r.png
Results/modified_alen_r/dicm_05_alen_r.png
```

Generated comparison panels:

```text
Results/comparisons/dicm_01_comparison.png
Results/comparisons/dicm_02_comparison.png
Results/comparisons/dicm_03_comparison.png
Results/comparisons/dicm_04_comparison.png
Results/comparisons/dicm_05_comparison.png
```

Generated metrics:

```text
Results/comparisons/alen_r_metrics.csv
```

## Metrics Reported

The script calculates basic no-reference statistics:

| Metric | Meaning |
|---|---|
| Brightness | Mean grayscale intensity |
| Contrast | Standard deviation of grayscale intensity |
| Entropy | Information distribution in intensity histogram |
| Sharpness | Variance of Laplacian |
| Noise estimate | Residual standard deviation after Gaussian blur |

These are simple statistics for comparison, not full-reference image quality metrics. Since there are no ground-truth enhanced images for these selected DICM samples, the project focuses on visual comparison and no-reference statistics.

## Result Summary

The main metric file is:

```text
Results/comparisons/alen_r_metrics.csv
```

Brightness and contrast summary:

| Image | ALEN brightness | ALEN-R brightness | ALEN contrast | ALEN-R contrast |
|---|---:|---:|---:|---:|
| `dicm_01` | 34.18 | 44.80 | 33.44 | 37.08 |
| `dicm_02` | 28.83 | 36.35 | 47.95 | 50.14 |
| `dicm_03` | 36.96 | 46.08 | 49.73 | 52.46 |
| `dicm_04` | 49.39 | 56.98 | 67.46 | 67.99 |
| `dicm_05` | 24.48 | 32.65 | 41.19 | 49.65 |

Across the five selected images, ALEN-R increases mean brightness and contrast compared with the ALEN baseline output. The improvement is intentionally small and post-processing based, so the base paper implementation remains clearly identifiable.

## Reports

Full report:

```text
reports/latex/alen_r_low_light_report.tex
output/pdf/alen_r_low_light_report.pdf
```

One-page modification summary:

```text
reports/latex/alen_r_modification_summary.tex
output/pdf/alen_r_modification_summary.pdf
```

Compile the LaTeX documents:

```powershell
cd "E:\DIP Project\reports\latex"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="..\..\output\pdf" alen_r_low_light_report.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="..\..\output\pdf" alen_r_modification_summary.tex
```

## Faculty Submission Checklist

| Required component | Location |
|---|---|
| Base paper PDF/preprint | `Base_Paper/ALEN_author_preprint_arXiv_2407.19708.pdf` |
| Official paper metadata | `Base_Paper/paper_metadata_and_access_note.txt` |
| Baseline code | `Base_Code/ALEN_original/` |
| Baseline results | `Results/baseline_alen/` |
| Code-method alignment verification | `Docs/alen_methodology_code_alignment.md` |
| Modified code | `Modified_Code/alen_r_refinement.py` |
| Modified results | `Results/modified_alen_r/` |
| Visual comparisons | `Results/comparisons/` |
| Metric CSV | `Results/comparisons/alen_r_metrics.csv` |
| One-page modification summary | `Docs/modification_summary_one_page.md` |
| One-page modification PDF | `output/pdf/alen_r_modification_summary.pdf` |
| Full report PDF | `output/pdf/alen_r_low_light_report.pdf` |

## How To Explain This Project In Viva

Use this short explanation:

> My base paper is ALEN, a 2025 Springer Multimedia Systems journal paper for low-light image enhancement. I reproduced the baseline using the official GitHub code and pretrained weights. Then I added a separate ALEN-R refinement stage after the baseline output. The modification applies adaptive gamma correction, conservative CLAHE, noise-aware denoising, and mild sharpening. I compared the input, ALEN baseline, and ALEN-R output using visual panels and basic brightness/contrast metrics.

If asked why the model was not retrained:

> The project requirement asks for implementation and a small improvement, not publication-level retraining. Retraining ALEN would require the original training datasets, large compute, and time. So I preserved the official trained model and implemented a controlled post-processing improvement that is reproducible on a normal system.

If asked whether the baseline was changed:

> No. The baseline code is the official ALEN inference pipeline. The modified method is separate in `Modified_Code/alen_r_refinement.py`, so the comparison is clear.

## Limitations

- The official Springer PDF may require institutional access.
- The experiment uses five selected DICM images for a practical class submission.
- The metrics are no-reference statistics because ground-truth enhanced images are not available for the selected samples.
- ALEN-R is a lightweight post-processing improvement, not a retrained neural network.

## Troubleshooting

### Missing model weights

If baseline inference fails because model files are missing, verify that the following files exist:

```text
Base_Code/ALEN_original/Models/CLASSIFICATION.pt
Base_Code/ALEN_original/Models/COLOR.pt
Base_Code/ALEN_original/Models/GLOBAL.pt
Base_Code/ALEN_original/Models/LOCAL.pt
```

### No baseline result found

If `alen_r_refinement.py` says that no baseline output was found, rerun:

```powershell
cd "E:\DIP Project\Base_Code\ALEN_original"
python inference.py
```

Then make sure baseline PNG files are present in:

```text
Results/baseline_alen/
```

### LaTeX PDF does not compile

Make sure MiKTeX or another LaTeX distribution is installed and `pdflatex` is available from PowerShell.

### CUDA is not available

The ALEN inference script can run on CPU, but it may be slower. If CUDA is available, PyTorch will use the GPU automatically.

## Final Notes

The final package is organized so the faculty can directly inspect:

1. the 2025 Springer journal paper metadata,
2. the official ALEN baseline implementation,
3. the reproduced baseline results,
4. the proposed ALEN-R modified code,
5. the modified results and comparison panels,
6. the one-page modification summary,
7. the full report PDF.

This makes the submission traceable from paper selection to implementation, modification, and results.
