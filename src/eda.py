"""End-to-end exploratory data analysis on scikit-learn's Wine dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_wine

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid", context="notebook")

def main():
    bunch = load_wine(as_frame=True)
    df = bunch.frame.copy()
    df["target_name"] = df["target"].map(dict(enumerate(bunch.target_names)))

    print("\nDATASET OVERVIEW")
    print(f"Rows: {len(df):,} | Columns: {df.shape[1]}")
    print("\nDATA TYPES\n", df.dtypes)
    print("\nMISSING VALUES\n", df.isna().sum())
    print("\nDUPLICATE ROWS:", int(df.duplicated().sum()))
    print("\nDESCRIPTIVE STATISTICS\n", df.describe().T.round(2))
    print("\nCLASS COUNTS\n", df["target_name"].value_counts())

    df.describe().T.to_csv(OUT / "descriptive_statistics.csv")
    df["target_name"].value_counts().rename_axis("class").to_csv(OUT / "class_counts.csv")

    ax = sns.countplot(data=df, x="target_name")
    ax.set(title="Wine class distribution", xlabel="Wine class", ylabel="Count")
    plt.tight_layout(); plt.savefig(OUT / "class_distribution.png", dpi=160); plt.close()

    numeric = df.drop(columns=["target", "target_name"])
    numeric.hist(figsize=(15, 12), bins=18, edgecolor="white")
    plt.suptitle("Feature distributions", y=1.01)
    plt.tight_layout(); plt.savefig(OUT / "feature_distributions.png", dpi=160); plt.close()

    plt.figure(figsize=(13, 10))
    sns.heatmap(numeric.corr(), cmap="vlag", center=0, annot=False)
    plt.title("Feature correlation heatmap")
    plt.tight_layout(); plt.savefig(OUT / "correlation_heatmap.png", dpi=160); plt.close()

    report = [
        "WINE DATASET — EDA SUMMARY",
        f"Rows: {len(df)}",
        f"Numeric features: {numeric.shape[1]}",
        f"Missing cells: {int(df.isna().sum().sum())}",
        f"Duplicate rows: {int(df.duplicated().sum())}",
        "Class counts:",
        df["target_name"].value_counts().to_string(),
        "",
        "Highest absolute feature correlations:",
        numeric.corr().abs().where(lambda x: x < 1).stack().sort_values(ascending=False).head(10).to_string(),
    ]
    (OUT / "eda_summary.txt").write_text("\n".join(report), encoding="utf-8")
    print(f"\nAnalysis complete. Files saved to: {OUT}")

if __name__ == "__main__":
    main()
