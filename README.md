# Exploratory Data Analysis — Wine Dataset

[![Python project checks](https://github.com/Mariyalaraghubhavesh1/Exploratory-Data-Analysis/actions/workflows/python-checks.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/Exploratory-Data-Analysis/actions/workflows/python-checks.yml) · [Source code](src/eda.py) · [Notebook](notebooks/01_exploratory_data_analysis.ipynb) · [Interview Q&A](docs/INTERVIEW_QA.md)

A reproducible exploratory data analysis (EDA) project using the **Wine recognition dataset** bundled with scikit-learn. The project examines data structure, quality, distributions, class-level patterns, correlations, and IQR-based outlier flags.

**Author:** Mariyala Raghubhavesh  
**Language:** Python  
**Project type:** Data Analysis / Exploratory Data Analysis

## Project goals

- Understand the dataset dimensions, data types, and descriptive statistics.
- Check missing values and duplicate records.
- Visualize the distribution of the three wine classes.
- Explore numerical feature distributions and skewness.
- Identify strong pairwise correlations without interpreting them as causation.
- Compare feature means across wine classes.
- Screen for potential outliers using the interquartile range (IQR).
- Export reusable charts, tables, and a text summary.

## Dataset

The project uses `sklearn.datasets.load_wine`, so a separate dataset download is not required.

- **178** observations
- **13** numeric input features
- **3** target classes
- **0** missing values in the bundled dataset

The dataset is small and curated. Findings should not be generalized to all wines or treated as a production quality-control system.

## Technology stack

Python 3.10+, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Jupyter Notebook.

## Run locally

```bash
git clone https://github.com/Mariyalaraghubhavesh1/Exploratory-Data-Analysis.git
cd Exploratory-Data-Analysis

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python src/eda.py
```

To run the full notebook, open `notebooks/01_exploratory_data_analysis.ipynb` in Jupyter or upload it to Google Colab, then run the cells from top to bottom.

## Repository structure

```text
Exploratory-Data-Analysis/
├── docs/
│   └── INTERVIEW_QA.md
├── notebooks/
│   └── 01_exploratory_data_analysis.ipynb
├── src/
│   └── eda.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Outputs

Running the notebook or script creates an `outputs/` folder containing analysis artifacts such as:

- Descriptive statistics and class-count CSV files
- Class-wise feature means and correlation matrix
- Class distribution and feature distribution charts
- Correlation heatmap and alcohol-by-class boxplot
- Text-based EDA summary

Generated outputs are excluded from Git by `.gitignore`; run the analysis to reproduce them.

## Methodology

1. Load the Wine dataset from scikit-learn.
2. Inspect records, dimensions, feature types, and summary statistics.
3. Evaluate missingness and duplicate records.
4. Analyze target balance and feature distributions.
5. Explore Pearson correlations and class-wise feature means.
6. Screen numerical features for IQR-based outlier flags.
7. Export charts and summary tables for review.

## Important interpretation notes

- Correlation indicates association, not causation.
- IQR outlier flags are candidates for investigation, not automatic deletion instructions.
- This repository is an EDA project; it does not claim to be a trained or deployed prediction model.
- Run the notebook in your own environment to reproduce the outputs.

## Interview preparation

See [Interview and Viva Questions](docs/INTERVIEW_QA.md) for concise explanations of the methods, findings, and limitations.

## License

This repository is provided for educational and portfolio purposes.

## Portfolio overview

See [PORTFOLIO.md](PORTFOLIO.md) for the central index of all four Data Science projects.

## Automated reproducibility and output artifacts

The GitHub Actions workflow runs the complete EDA script on every push and pull request, verifies the expected CSV, text, and PNG outputs, and uploads the generated `outputs/` directory as an Actions artifact named `eda-analysis-outputs`. Open the [Actions workflow](https://github.com/Mariyalaraghubhavesh1/Exploratory-Data-Analysis/actions/workflows/python-checks.yml), select a successful run, and download the artifact from its **Artifacts** section.
