import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# POSTSIGNAL - DATA VISUALIZATION MODULE
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "02_Dataset" / "processed"

OUTPUT_DIR = BASE_DIR / "08_Reports" / "visualizations"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["figure.dpi"] = 120


# ==========================================
# 1. LOAD DATA
# ==========================================

def load_data(filename):

    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing file: {file_path}"
        )

    df = pd.read_csv(file_path, encoding="utf-8-sig")

    df.columns = df.columns.str.strip().str.upper()

    return df


print("\nLoading Oracle analysis results...\n")

overall = load_data("overall_performance.csv")
category = load_data("category_analysis.csv")
publishing_day = load_data("publishing_day_analysis.csv")
publishing_hour = load_data("publishing_hour_analysis.csv")
top_videos = load_data("top_10_videos.csv")
ranking = load_data("category_ranking.csv")


# Convert numerical columns

numeric_columns = {
    "category": [
        "TOTAL_VIDEOS", "TOTAL_VIEWS", "AVG_ENGAGEMENT"
    ],

    "publishing_day": [
        "TOTAL_VIDEOS", "AVG_VIEWS", "AVG_ENGAGEMENT"
    ],

    "publishing_hour": [
        "TOTAL_VIDEOS", "AVG_VIEWS", "AVG_ENGAGEMENT",
        "PUBLISH_HOUR"
    ],

    "top_videos": [
        "VIEWS", "LIKES", "COMMENT_COUNT", "ENGAGEMENT_RATE"
    ],

    "ranking": [
        "AVG_ENGAGEMENT", "CATEGORY_RANK"
    ]
}

datasets = {
    "category": category,
    "publishing_day": publishing_day,
    "publishing_hour": publishing_hour,
    "top_videos": top_videos,
    "ranking": ranking
}

for name, columns in numeric_columns.items():

    for col in columns:

        if col in datasets[name].columns:
            datasets[name][col] = pd.to_numeric(
                datasets[name][col],
                errors="coerce"
            )


print("All six CSV files loaded successfully!")


# ==========================================
# 2. CATEGORY PERFORMANCE
# ==========================================

print("\nGenerating Category Performance Chart...")

data = category.sort_values(
    "AVG_ENGAGEMENT",
    ascending=True
)

plt.figure(figsize=(12, 8))

sns.barplot(
    data=data,
    x="AVG_ENGAGEMENT",
    y="CATEGORY_NAME"
)

plt.title(
    "Video Category Performance",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Average Engagement Rate")
plt.ylabel("Video Category")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "01_category_performance.png",
    dpi=300
)

plt.close()


# ==========================================
# 3. PUBLISHING DAY ANALYSIS
# ==========================================

print("Generating Publishing Day Chart...")

plt.figure(figsize=(11, 6))

sns.barplot(
    data=publishing_day,
    x="PUBLISH_DAY",
    y="AVG_ENGAGEMENT"
)

plt.title(
    "Best Days to Publish Videos",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Publishing Day")
plt.ylabel("Average Engagement")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "02_publishing_day.png",
    dpi=300
)

plt.close()


# ==========================================
# 4. PUBLISHING HOUR ANALYSIS
# ==========================================

print("Generating Publishing Hour Chart...")

hour_data = publishing_hour.sort_values(
    "PUBLISH_HOUR"
)

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=hour_data,
    x="PUBLISH_HOUR",
    y="AVG_ENGAGEMENT",
    marker="o",
    linewidth=2
)

plt.title(
    "Video Engagement by Publishing Hour",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Publishing Hour")
plt.ylabel("Average Engagement")

plt.xticks(range(0, 24))

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "03_publishing_hour.png",
    dpi=300
)

plt.close()


# ==========================================
# 5. TOP 10 VIDEOS
# ==========================================

print("Generating Top 10 Videos Chart...")

top_data = top_videos.sort_values(
    "ENGAGEMENT_RATE",
    ascending=True
)

plt.figure(figsize=(13, 8))

sns.barplot(
    data=top_data,
    x="ENGAGEMENT_RATE",
    y="TITLE"
)

plt.title(
    "Top 10 Videos by Engagement Rate",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Engagement Rate")
plt.ylabel("Video Title")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "04_top_10_videos.png",
    dpi=300
)

plt.close()


# ==========================================
# 6. CATEGORY RANKING
# ==========================================

print("Generating Category Ranking Chart...")

rank_data = ranking.sort_values(
    "CATEGORY_RANK",
    ascending=True
)

plt.figure(figsize=(12, 8))

sns.barplot(
    data=rank_data,
    x="AVG_ENGAGEMENT",
    y="CATEGORY_NAME"
)

plt.title(
    "Category-wise Engagement Ranking",
    fontsize=17,
    fontweight="bold"
)

plt.xlabel("Average Engagement Rate")
plt.ylabel("Category")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "05_category_ranking.png",
    dpi=300
)

plt.close()


# ==========================================
# 7. PRINT KEY INSIGHTS
# ==========================================

print("\n")
print("=" * 55)
print("          POSTSIGNAL - KEY FINDINGS")
print("=" * 55)

print("\nOVERALL PERFORMANCE")

print(overall.to_string(index=False))


print("\nTOP 5 VIDEO CATEGORIES")

print(
    category.sort_values(
        "AVG_ENGAGEMENT",
        ascending=False
    ).head(5).to_string(index=False)
)


print("\nBEST PUBLISHING DAYS")

print(
    publishing_day.sort_values(
        "AVG_ENGAGEMENT",
        ascending=False
    ).head(5).to_string(index=False)
)


print("\nBEST PUBLISHING HOURS")

print(
    publishing_hour.sort_values(
        "AVG_ENGAGEMENT",
        ascending=False
    ).head(5).to_string(index=False)
)


print("\nTOP PERFORMING VIDEO")

print(
    top_videos.sort_values(
        "ENGAGEMENT_RATE",
        ascending=False
    ).head(1).to_string(index=False)
)


print("\n" + "=" * 55)

print("ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")

print(f"\nCharts saved at:\n{OUTPUT_DIR}")

print("=" * 55)