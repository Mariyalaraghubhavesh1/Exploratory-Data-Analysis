# Exploratory Data Analysis — Wine Dataset

A reproducible EDA project using the built-in scikit-learn Wine dataset. It demonstrates data inspection, quality checks, descriptive statistics, univariate analysis, correlation analysis, and feature relationships.

## Objectives
- Inspect dataset shape, feature types, missing values, and duplicates.
- Summarize feature distributions and class balance.
- Explore correlations and class-wise patterns.
- Export clean charts and a text summary for review.

## Tech stack
Python 3.10+, pandas, NumPy, Matplotlib, Seaborn, scikit-learn.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/eda.py
```

Outputs are saved in `outputs/`. The dataset is loaded from scikit-learn, so no manual download is required.

## Project structure
```
.
├── src/eda.py
├── outputs/              # generated on first run
├── requirements.txt
└── README.md
```

## Methodology
1. Load the Wine classification dataset.
2. Build a pandas DataFrame with readable target labels.
3. Run structural, quality, and statistical checks.
4. Generate class distribution, feature distributions, and correlation heatmap.
5. Save a concise report and plots.

## Important note
This repository contains an educational analysis, not a production quality-control system. Conclusions should be interpreted in the context of this small, curated dataset.

## Notebook and interview preparation
- **Jupyter notebook:** `notebooks/01_exploratory_data_analysis.ipynb`
- **Interview / viva questions:** `docs/INTERVIEW_QA.md`
