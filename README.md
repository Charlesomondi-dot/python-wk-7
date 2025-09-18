# Iris Dataset Analysis Assignment

## Objective
- Load and analyze the Iris dataset using pandas.
- Visualize results with matplotlib and seaborn.
- Summarize findings and observations.

## Files
- `iris_analysis.ipynb`: Jupyter notebook with step-by-step analysis, code, and visualizations.
- `iris_analysis.py`: Python script version of the analysis (see below for code summary).

## Steps Performed

### 1. Data Loading and Exploration
- Loaded the Iris dataset using `sklearn.datasets.load_iris`.
- Inspected the first few rows and checked for missing values.
- Explored data types and cleaned the dataset (no missing values found).

### 2. Basic Data Analysis
- Computed basic statistics (mean, median, standard deviation) for numerical columns.
- Grouped data by species and calculated mean values for each group.
- Noted distinct average measurements for each species.

### 3. Data Visualization
Created four types of visualizations:
- **Line Chart:** Sepal length over sample index.
- **Bar Chart:** Average petal length per species.
- **Histogram:** Distribution of sepal width.
- **Scatter Plot:** Sepal length vs. petal length, colored by species.

All plots are customized with titles, axis labels, and legends for clarity.

### 4. Findings and Observations
- The Iris dataset contains three distinct species with clear differences in measurements.
- Sepal and petal lengths show strong relationships, especially across species.
- Visualizations highlight these differences and patterns.
- No missing data, so analysis is straightforward.

## How to Run

### Jupyter Notebook
Open `iris_analysis.ipynb` in Jupyter or VS Code and run all cells to see outputs and visualizations.

### Python Script
Run `iris_analysis.py` in your terminal:
```
powershell
python iris_analysis.py
```

## Requirements
- Python 3.x
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn

Install requirements with:
```
pip install pandas numpy matplotlib seaborn scikit-learn
```

## Dataset Source
- [UCI Machine Learning Repository - Iris Dataset](https://archive.ics.uci.edu/ml/datasets/iris)
- Loaded via `sklearn.datasets.load_iris()`

## Author
- Charles Omondi

---
For any questions or improvements, feel free to reach out.
