import pandas as pd

# Load the sales dataset
df = pd.read_csv("data/sales_data.csv", encoding="latin-1")

# Display basic information
print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Check basic statistics
print("\nStatistical Summary:")
print(df.describe())
# Remove duplicate records
df = df.drop_duplicates()

# Check the cleaned dataset
print("\nAfter Removing Duplicates:")
print("New Dataset Shape:", df.shape)

# Save cleaned dataset
df.to_csv("data/cleaned_sales_data.csv", index=False)

print("\nCleaned dataset saved successfully!")