"""
Analyzing Data with Pandas and Visualizing Results with Matplotlib
Objective:
- Load and analyze the Iris dataset using pandas.
- Visualize results with matplotlib and seaborn.
- Summarize findings.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Task 1: Load and Explore the Dataset
try:
    iris = load_iris(as_frame=True)
    df = iris.frame
    print('Dataset loaded successfully.')
except Exception as e:
    print(f'Error loading dataset: {e}')
    exit(1)

print("\nFirst five rows:")
print(df.head())

print("\nData info:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

# Clean dataset (if any missing values)
df_clean = df.dropna()
print(f"\nShape after cleaning: {df_clean.shape}")

# Task 2: Basic Data Analysis
print("\nBasic statistics:")
print(df_clean.describe())

print("\nGroup by species and compute mean of numerical columns:")
grouped = df_clean.groupby('target').mean()
print(grouped)

print("\nObservation:")
print("- Each species has distinct average measurements.")
print("- No missing values in the dataset.")
print("- The dataset is well-structured for analysis.")

# Task 3: Data Visualization
# Map target to species names for easier plotting
df_clean['species'] = df_clean['target'].map(dict(enumerate(iris.target_names)))

# Line chart: Sepal length over samples
plt.figure(figsize=(10,5))
plt.plot(df_clean.index, df_clean['sepal length (cm)'], label='Sepal Length')
plt.title('Sepal Length Over Samples')
plt.xlabel('Sample Index')
plt.ylabel('Sepal Length (cm)')
plt.legend()
plt.tight_layout()
plt.show()

# Bar chart: Average petal length per species
avg_petal_length = df_clean.groupby('species')['petal length (cm)'].mean()
avg_petal_length.plot(kind='bar', color=['#4c72b0', '#55a868', '#c44e52'])
plt.title('Average Petal Length per Species')
plt.xlabel('Species')
plt.ylabel('Average Petal Length (cm)')
plt.tight_layout()
plt.show()

# Histogram: Distribution of sepal width
plt.figure(figsize=(8,5))
plt.hist(df_clean['sepal width (cm)'], bins=20, color='skyblue', edgecolor='black')
plt.title('Distribution of Sepal Width')
plt.xlabel('Sepal Width (cm)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

# Scatter plot: Sepal length vs Petal length
plt.figure(figsize=(8,6))
sns.scatterplot(x='sepal length (cm)', y='petal length (cm)', hue='species', data=df_clean, palette='Set2')
plt.title('Sepal Length vs Petal Length by Species')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend(title='Species')
plt.tight_layout()
plt.show()

print("""
Findings and Observations:
- The Iris dataset contains three distinct species with clear differences in measurements.
- Sepal and petal lengths show strong relationships, especially across species.
- Visualizations help highlight these differences and patterns.
- No missing data, so analysis is straightforward.

End of Analysis
""")