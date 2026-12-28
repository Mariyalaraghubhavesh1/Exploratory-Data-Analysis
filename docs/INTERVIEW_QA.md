# Interview / Viva Preparation — Wine Dataset EDA

Use these answers to explain the work accurately. The project is exploratory data analysis; it is not a deployed machine-learning model.

## Core concepts

1. **What is Exploratory Data Analysis (EDA)?**  
   EDA is the process of inspecting, summarizing, and visualizing a dataset to understand its structure, quality, distributions, and relationships before further analysis or modeling.

2. **Which dataset did you use?**  
   I used the Wine recognition dataset available through scikit-learn's `load_wine()` function. It contains 178 observations, 13 numeric features, and three target classes.

3. **Why did you choose this dataset?**  
   It is a compact, well-known classification dataset that allows me to demonstrate data inspection, visualization, correlation analysis, and class-wise comparisons without relying on an external download.

4. **Which libraries did you use?**  
   pandas and NumPy for data handling, Matplotlib and Seaborn for visualization, and scikit-learn to load the dataset.

5. **How did you check data quality?**  
   I inspected data types, missing-value counts, and duplicate rows, and reviewed descriptive statistics for numerical features.

6. **What is a missing value?**  
   A missing value is an absent observation for a field. Missingness should be investigated before deciding whether to remove or impute values.

7. **Why check duplicate rows?**  
   Duplicate records can unintentionally give repeated observations extra weight and distort summaries or later model training.

## Analysis and visualization

8. **What does a histogram show?**  
   It shows the distribution of a numerical variable, including its spread, shape, skewness, and possible unusual values.

9. **Why did you use a count plot?**  
   A count plot shows the number of records in each target class and helps assess class balance.

10. **What is correlation?**  
    Correlation measures the strength and direction of association between two variables. Pearson correlation measures linear association and ranges from -1 to +1.

11. **Does correlation prove causation?**  
    No. Correlation alone does not show that one variable causes another.

12. **Why use a heatmap?**  
    A heatmap makes it easier to identify groups of positively or negatively correlated numerical features.

13. **What is skewness?**  
    Skewness describes the asymmetry of a distribution. Positive skew indicates a longer right tail; negative skew indicates a longer left tail.

14. **What is the IQR method?**  
    The interquartile range is Q3 minus Q1. A common screening rule flags values below Q1 - 1.5 × IQR or above Q3 + 1.5 × IQR.

15. **Should every IQR-flagged value be removed?**  
    No. An outlier may be a valid observation. It should be investigated using context and domain knowledge before any treatment.

## Project-specific questions

16. **What did your analysis find about missing values?**  
    The bundled Wine dataset has no missing cells. The notebook checks this directly rather than assuming it.

17. **What are the main outputs?**  
    The project generates descriptive statistics, class counts, class-wise means, a correlation matrix, visualizations, and a text summary in the `outputs/` folder.

18. **Why save outputs as CSV files?**  
    CSV files make summary tables easy to inspect, reuse, and load into other analysis tools.

19. **Why is the dataset limitation important?**  
    It contains only 178 curated observations. Its patterns may not represent larger or real-world wine datasets.

20. **Is this a machine-learning prediction project?**  
    No. This repository focuses on EDA. It loads a dataset with target labels but does not claim to train, validate, or deploy a predictive model.

21. **What would you do next?**  
    I would use the findings to plan a separate classification workflow, establish a baseline, split data appropriately, and evaluate models with suitable metrics. That would be a distinct modeling task.

## A concise project explanation

“I performed exploratory data analysis on the Wine recognition dataset using Python. I inspected the dataset structure and quality, reviewed descriptive statistics, analyzed class distribution, visualized feature distributions, explored correlations, compared feature means across classes, and screened for potential outliers using the IQR rule. I exported reusable tables and charts. The project helped me understand the dataset before any future modeling, and I kept the conclusions within the limitations of this small dataset.”
