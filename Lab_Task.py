import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("catalog.csv")
print("✅ Dataset loaded successfully!")
print("Shape of dataset:", df.shape)

print("\nColumns:\n", df.columns)
print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDescriptive Statistics:")
print(df.describe(include='all'))

df.columns = [c.strip().replace(" ", "").replace("/", "").lower() for c in df.columns]

if 'date' in df.columns:
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month

missing = df.isnull().sum().sort_values(ascending=False)
print("\nTop 10 Columns with Missing Values:\n", missing.head(10))

if 'country_name' in df.columns:
    plt.figure(figsize=(10,5))
    df['country_name'].value_counts().head(10).plot(kind='bar', color='skyblue')
    plt.title("Top 10 Countries by Landslide Events")
    plt.xlabel("Country")
    plt.ylabel("Number of Events")
    plt.tight_layout()
    plt.show()

if 'year' in df.columns:
    plt.figure(figsize=(10,5))
    df['year'].value_counts().sort_index().plot(kind='bar', color='lightgreen')
    plt.title("Landslide Events per Year")
    plt.xlabel("Year")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

if 'population' in df.columns:
    plt.figure(figsize=(8,4))
    df['population'].dropna().clip(upper=df['population'].quantile(0.99)).hist(bins=40, color='orange')
    plt.title("Population Distribution (Clipped at 99th percentile)")
    plt.xlabel("Population")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

if 'distance' in df.columns:
    plt.figure(figsize=(8,4))
    df['distance'].dropna().hist(bins=40, color='purple')
    plt.title("Distance Distribution")
    plt.xlabel("Distance")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.show()

num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
if len(num_cols) >= 2:
    corr = df[num_cols].corr()
    plt.figure(figsize=(8,6))
    plt.imshow(corr, cmap='coolwarm', interpolation='nearest')
    plt.colorbar(label='Correlation')
    plt.xticks(range(len(num_cols)), num_cols, rotation=90)
    plt.yticks(range(len(num_cols)), num_cols)
    plt.title("Correlation Matrix (Numeric Columns)")
    plt.tight_layout()
    plt.show()

print("\n=== Landslide Data Summary ===")
print("Total Records:", len(df))
if 'country_name' in df.columns:
    print("Countries Covered:", df['country_name'].nunique())
if 'year' in df.columns:
    print("Years Covered:", df['year'].min(), "-", df['year'].max())
if 'trigger' in df.columns:
    print("Most Common Trigger:", df['trigger'].mode()[0])
if 'fatalities' in df.columns:
    print("Highest Fatalities Recorded:", df['fatalities'].max())

df.to_csv("catalog_cleaned.csv", index=False)
print("\n✅ Cleaned data saved as catalog_cleaned.csv")
print("\n🎯 Analysis completed successfully!")