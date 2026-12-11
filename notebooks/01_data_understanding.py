
import pandas as pd

# 1. Load the dataset
df = pd.read_csv("data/Crop_recommendation.csv")

print("DATASET LOADED SUCCESSFULLY!")

# 2. Display first five records
print("\nFirst Five Records:")
print(df.head())

# 3. Display dataset dimensions
print("\nDataset Shape:")
print(df.shape)

print("Number of Rows:", df.shape[0])
print("Number of Columns:", df.shape[1])

# 4. Display dataset information
print("\nDataset Information:")
df.info()

# 5. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

print("\nTotal Missing Values:", df.isnull().sum().sum())

# 6. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 7. Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# 8. Display column names
print("\nColumn Names:")
print(df.columns.tolist())

print("\nDATA UNDERSTANDING COMPLETED!")
