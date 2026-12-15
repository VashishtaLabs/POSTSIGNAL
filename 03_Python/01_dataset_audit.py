import pandas as pd
import os

# Dataset location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(
    BASE_DIR,
    "02_Dataset",
    "raw",
    "INvideos.csv"
)

print("=" * 55)
print("          POSTSIGNAL | DATASET AUDIT")
print("=" * 55)

# Load dataset
df = pd.read_csv(DATASET_PATH)

# 1. Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("Total rows:", df.shape[0])
print("Total columns:", df.shape[1])

# 2. Column names
print("\n2. COLUMN NAMES")
print(df.columns.tolist())

# 3. Data types
print("\n3. DATA TYPES")
print(df.dtypes)

# 4. Missing values
print("\n4. MISSING VALUES")
print(df.isnull().sum())

# 5. Duplicate records
print("\n5. DUPLICATE RECORDS")
print("Duplicates:", df.duplicated().sum())

# 6. Zero-view videos
print("\n6. ZERO-VIEW VIDEOS")
print("Count:", (df["views"] == 0).sum())

# 7. Unavailable or removed videos
print("\n7. REMOVED / UNAVAILABLE VIDEOS")
print(df["video_error_or_removed"].value_counts(dropna=False))

# 8. Basic statistics
print("\n8. NUMERICAL SUMMARY")
print(df[["views", "likes", "dislikes", "comment_count"]].describe())

# 9. Publish time conversion check
print("\n9. PUBLISH TIME SAMPLE")
print(df["publish_time"].head())

print("\n" + "=" * 55)
print("          DATASET AUDIT COMPLETED")
print("=" * 55)