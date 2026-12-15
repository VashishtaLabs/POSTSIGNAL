import pandas as pd
import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    BASE_DIR, "02_Dataset", "processed",
    "video_latest_snapshot.csv"
)

CATEGORY_PATH = os.path.join(
    BASE_DIR, "02_Dataset", "raw",
    "IN_category_id.json"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR, "02_Dataset", "processed",
    "oracle_import.csv"
)

df = pd.read_csv(DATA_PATH)

with open(CATEGORY_PATH, "r", encoding="utf-8") as f:
    category_data = json.load(f)

category_map = {
    int(item["id"]): item["snippet"]["title"]
    for item in category_data["items"]
}

df["category_id"] = pd.to_numeric(
    df["category_id"], errors="coerce"
)

df["category_name"] = df["category_id"].map(category_map)

columns = [
    "video_id",
    "title",
    "channel_title",
    "category_name",
    "publish_day",
    "publish_hour",
    "views",
    "likes",
    "comment_count",
    "engagement_rate"
]

sql_df = df[columns].copy()

# Replace infinite values with missing values
sql_df = sql_df.replace([float("inf"), float("-inf")], pd.NA)

# Export
sql_df.to_csv(OUTPUT_PATH, index=False)

print("Oracle import file created successfully!")
print("Records:", len(sql_df))
print("File:", OUTPUT_PATH)