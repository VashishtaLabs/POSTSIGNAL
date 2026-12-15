import pandas as pd
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_PATH = os.path.join(
    BASE_DIR, "02_Dataset", "raw", "INvideos.csv"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR, "02_Dataset", "processed"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

print("\nPOSTSIGNAL | DATA CLEANING PIPELINE")
print("-" * 45)

# 1. Load original dataset
df = pd.read_csv(RAW_PATH)

original_rows = len(df)

print("Original records:", original_rows)

# 2. Remove exact duplicate rows
df = df.drop_duplicates()

# 3. Remove records without video IDs
df = df.dropna(subset=["video_id"])

# 4. Convert numerical columns
numeric_columns = [
    "views", "likes", "dislikes", "comment_count", "category_id"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# 5. Remove records with invalid numerical values
df = df.dropna(subset=["views", "likes", "comment_count"])

# 6. Handle invalid negative values
for col in ["views", "likes", "dislikes", "comment_count"]:
    if col in df.columns:
        df = df[df[col].isna() | (df[col] >= 0)]

# 7. Convert publishing timestamps
df["publish_time"] = pd.to_datetime(
    df["publish_time"],
    errors="coerce",
    utc=True
)

# 8. Convert trending dates
df["trending_date"] = pd.to_datetime(
    df["trending_date"],
    format="%y.%d.%m",
    errors="coerce"
)

# 9. Extract publishing information
df["publish_day"] = df["publish_time"].dt.day_name()
df["publish_hour"] = df["publish_time"].dt.hour

# 10. Calculate engagement rate
df["engagement_rate"] = (
    (df["likes"] + df["comment_count"]) /
    df["views"].replace(0, pd.NA)
) * 100

# 11. Identify unavailable videos
df["is_unavailable"] = (
    df["video_error_or_removed"]
    .astype(str)
    .str.lower()
    .isin(["true", "1"])
)

# 12. Export cleaned historical dataset
cleaned_path = os.path.join(
    OUTPUT_DIR, "INvideos_cleaned.csv"
)

df.to_csv(cleaned_path, index=False)

# 13. Create latest snapshot per video
latest = (
    df.sort_values("trending_date")
      .drop_duplicates(subset="video_id", keep="last")
)

latest_path = os.path.join(
    OUTPUT_DIR, "video_latest_snapshot.csv"
)

latest.to_csv(latest_path, index=False)

# 14. Generate data quality report
report_path = os.path.join(
    OUTPUT_DIR, "data_quality_report.txt"
)

with open(report_path, "w", encoding="utf-8") as f:
    f.write("POSTSIGNAL - DATA QUALITY REPORT\n")
    f.write("=" * 40 + "\n")
    f.write(f"Original records: {original_rows}\n")
    f.write(f"Cleaned records: {len(df)}\n")
    f.write(f"Latest video records: {len(latest)}\n")
    f.write(f"Unavailable records: {df['is_unavailable'].sum()}\n")
    f.write(f"Zero-view records: {(df['views'] == 0).sum()}\n")
    f.write(f"Missing publishing timestamps: {df['publish_time'].isna().sum()}\n")
    f.write(f"Missing trending dates: {df['trending_date'].isna().sum()}\n")

print("\nCLEANING COMPLETED")
print("-" * 45)
print("Cleaned records:", len(df))
print("Unique videos:", latest["video_id"].nunique())
print("Unavailable records:", df["is_unavailable"].sum())
print("Zero-view records:", (df["views"] == 0).sum())

print("\nFiles generated:")
print("1. INvideos_cleaned.csv")
print("2. video_latest_snapshot.csv")
print("3. data_quality_report.txt")