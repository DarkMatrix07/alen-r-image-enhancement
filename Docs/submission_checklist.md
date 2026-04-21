# Submission Checklist

Project title: ALEN-R: Post-Processing Refinement for Adaptive Low-Light Image Enhancement

Author: V Lakshmi Srikanth Chowdary (24BCE7021)

Faculty: Srinivas Kankanala

## Faculty Requirement Mapping

| Requirement | Project file/folder |
|---|---|
| 2025-2026 IEEE/Springer/Elsevier journal paper | `Base_Paper/paper_metadata_and_access_note.txt` |
| Base paper PDF | `Base_Paper/ALEN_author_preprint_arXiv_2407.19708.pdf` |
| Baseline code | `Base_Code/ALEN_original` |
| Baseline results | `Results/baseline_alen` |
| Verified module alignment | `Docs/alen_methodology_code_alignment.md` |
| Modified code | `Modified_Code/alen_r_refinement.py` |
| Modified results | `Results/modified_alen_r` |
| Before/baseline/after comparison | `Results/comparisons` |
| Metrics CSV | `Results/comparisons/alen_r_metrics.csv` |
| One-page modification note | `Docs/modification_summary_one_page.md` and `output/pdf/alen_r_modification_summary.pdf` |
| Full report | `reports/latex/alen_r_low_light_report.tex` and `output/pdf/alen_r_low_light_report.pdf` |

## Run Commands

Baseline:

```powershell
cd "E:\DIP Project\Base_Code\ALEN_original"
python inference.py
```

Modified:

```powershell
cd "E:\DIP Project"
python Modified_Code\alen_r_refinement.py
```

Compile report:

```powershell
cd "E:\DIP Project\reports\latex"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="..\..\output\pdf" alen_r_low_light_report.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="..\..\output\pdf" alen_r_modification_summary.tex
```
