import pandas as pd
import json
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(
    BASE_DIR, "02_Dataset", "processed",
    "video_latest_snapshot.csv"
)

CATEGORY_PATH = os.path.join(
    BASE_DIR, "02_Dataset", "raw",
    "IN_category_id.json"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR, "02_Dataset", "processed"
)

print("\nPOSTSIGNAL | ANALYTICS ENGINE")
print("=" * 45)

# Load latest video records
df = pd.read_csv(DATA_PATH)

# Load category mapping
with open(CATEGORY_PATH, "r", encoding="utf-8") as file:
    category_data = json.load(file)

categories = {
    int(item["id"]): item["snippet"]["title"]
    for item in category_data["items"]
}

df["category_id"] = pd.to_numeric(
    df["category_id"], errors="coerce"
)

df["category_name"] = df["category_id"].map(categories)

# Ensure numerical columns
for col in ["views", "likes", "comment_count", "engagement_rate"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Exclude unavailable and zero-view records from performance rankings
valid = df[
    (df["is_unavailable"] == False) &
    (df["views"] > 0)
].copy()

print("Total videos:", len(df))
print("Valid videos for analysis:", len(valid))

# ------------------------------------------------
# 1. CATEGORY PERFORMANCE
# ------------------------------------------------

category_analysis = (
    valid.groupby("category_name", dropna=False)
    .agg(
        total_videos=("video_id", "nunique"),
        total_views=("views", "sum"),
        average_views=("views", "mean"),
        average_engagement_rate=("engagement_rate", "mean"),
        total_likes=("likes", "sum"),
        total_comments=("comment_count", "sum")
    )
    .reset_index()
    .sort_values("average_engagement_rate", ascending=False)
)

category_analysis.to_csv(
    os.path.join(OUTPUT_DIR, "category_analysis.csv"),
    index=False
)

# ------------------------------------------------
# 2. PUBLISHING DAY PERFORMANCE
# ------------------------------------------------

valid["publish_day"] = valid["publish_day"].astype(str)

day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

day_analysis = (
    valid.groupby("publish_day")
    .agg(
        total_videos=("video_id", "nunique"),
        average_views=("views", "mean"),
        average_engagement_rate=("engagement_rate", "mean")
    )
    .reindex(day_order)
    .reset_index()
)

day_analysis.to_csv(
    os.path.join(OUTPUT_DIR, "publishing_day_analysis.csv"),
    index=False
)

# ------------------------------------------------
# 3. PUBLISHING HOUR PERFORMANCE
# ------------------------------------------------

valid["publish_hour"] = pd.to_numeric(
    valid["publish_hour"], errors="coerce"
)

hour_analysis = (
    valid.groupby("publish_hour")
    .agg(
        total_videos=("video_id", "nunique"),
        average_views=("views", "mean"),
        average_engagement_rate=("engagement_rate", "mean")
    )
    .reset_index()
    .sort_values("publish_hour")
)

hour_analysis.to_csv(
    os.path.join(OUTPUT_DIR, "publishing_hour_analysis.csv"),
    index=False
)

# ------------------------------------------------
# 4. TOP PERFORMING VIDEOS
# ------------------------------------------------

top_videos = valid.sort_values(
    "engagement_rate", ascending=False
).head(20)

top_videos.to_csv(
    os.path.join(OUTPUT_DIR, "top_videos.csv"),
    index=False
)

# ------------------------------------------------
# 5. OVERALL SUMMARY
# ------------------------------------------------

summary = {
    "total_videos": int(len(df)),
    "valid_videos": int(len(valid)),
    "total_views": int(valid["views"].sum()),
    "total_likes": int(valid["likes"].sum()),
    "total_comments": int(valid["comment_count"].sum()),
    "average_engagement_rate": round(
        valid["engagement_rate"].mean(), 2
    )
}

with open(
    os.path.join(OUTPUT_DIR, "overall_summary.json"),
    "w",
    encoding="utf-8"
) as file:
    json.dump(summary, file, indent=4)

print("\nANALYSIS COMPLETED")
print("=" * 45)

print("\nOVERALL SUMMARY")
for key, value in summary.items():
    print(f"{key}: {value}")

print("\nTOP 5 CATEGORIES")
print(
    category_analysis[
        ["category_name", "average_engagement_rate"]
    ].head()
)

print("\nTOP PUBLISHING DAYS")
print(
    day_analysis.sort_values(
        "average_engagement_rate", ascending=False
    ).head()
)

print("\nAll analysis files generated successfully!")