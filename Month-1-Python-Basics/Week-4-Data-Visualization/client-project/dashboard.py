
# Data Visualization Dashboard - Week 4 Client Project
# Uses the cleaned student data saved at the end of Week 3

from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")

# ---------- file paths ----------
BASE_DIR = Path(__file__).resolve().parent

# Location of cleaned student dataset
DATA_PATH = BASE_DIR.parents[1] / "data" / "cleaned_student_data.csv"

# Save all plots directly inside client-project
PLOTS_DIR = BASE_DIR

# ---------- load cleaned data ----------
df = pd.read_csv(DATA_PATH)

print("Rows loaded:", len(df))
print(df.describe().round(2))
print()

numeric_cols = ["study_hours", "attendance", "sleep_hours", "marks"]

# Validate required columns
required_cols = numeric_cols + ["department"]
missing_cols = [col for col in required_cols if col not in df.columns]

if missing_cols:
    raise ValueError(f"Missing required columns: {missing_cols}")

# ---------- plot 1: histograms of every feature ----------
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

for ax, col in zip(axes.flatten(), numeric_cols):
    sns.histplot(df[col], bins=8, kde=True, ax=ax)
    ax.set_title("Distribution of " + col)

plt.tight_layout()
plt.savefig(PLOTS_DIR / "1_histograms.png", dpi=150)
plt.close()

# ---------- plot 2: scatter plots (relationship with marks) ----------
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

for ax, col in zip(axes, ["study_hours", "attendance", "sleep_hours"]):
    sns.scatterplot(
        data=df,
        x=col,
        y="marks",
        hue="department",
        ax=ax
    )
    ax.set_title(col + " vs marks")

plt.tight_layout()
plt.savefig(PLOTS_DIR / "2_scatter_plots.png", dpi=150)
plt.close()

# ---------- plot 3: correlation heatmap ----------
plt.figure(figsize=(7, 5))

sns.heatmap(
    df[numeric_cols].corr(),
    annot=True,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.title("Correlation between features")
plt.tight_layout()
plt.savefig(PLOTS_DIR / "3_heatmap.png", dpi=150)
plt.close()

# ---------- plot 4: pairplot ----------
pair = sns.pairplot(
    df[numeric_cols + ["department"]],
    hue="department"
)

pair.fig.suptitle("Pairplot of all features", y=1.02)
pair.savefig(PLOTS_DIR / "4_pairplot.png", dpi=120)
plt.close("all")

# ---------- plot 5: comparison by department ----------
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

dept_marks = df.groupby("department")["marks"].mean().sort_values()

axes[0].bar(
    dept_marks.index,
    dept_marks.values,
    color="steelblue"
)
axes[0].set_title("Average marks by department")
axes[0].set_ylabel("Average marks")

sns.boxplot(
    data=df,
    x="department",
    y="study_hours",
    ax=axes[1]
)
axes[1].set_title("Study hours by department")

plt.tight_layout()
plt.savefig(PLOTS_DIR / "5_department_comparison.png", dpi=150)
plt.close()

# ---------- plot 6: final dashboard ----------
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Student Performance Dashboard", fontsize=18)

# Distribution of marks
sns.histplot(
    df["marks"],
    bins=8,
    kde=True,
    ax=axes[0, 0],
    color="teal"
)
axes[0, 0].set_title("Distribution of marks")

# Study hours vs marks
sns.scatterplot(
    data=df,
    x="study_hours",
    y="marks",
    hue="department",
    ax=axes[0, 1]
)

sns.regplot(
    data=df,
    x="study_hours",
    y="marks",
    scatter=False,
    color="black",
    ax=axes[0, 1]
)
axes[0, 1].set_title("Study hours vs marks")

# Correlation heatmap
sns.heatmap(
    df[numeric_cols].corr(),
    annot=True,
    cmap="coolwarm",
    vmin=-1,
    vmax=1,
    ax=axes[1, 0]
)
axes[1, 0].set_title("Correlation heatmap")

# Marks by department
sns.boxplot(
    data=df,
    x="department",
    y="marks",
    ax=axes[1, 1]
)
axes[1, 1].set_title("Marks by department")

plt.tight_layout()
plt.savefig(PLOTS_DIR / "6_dashboard.png", dpi=150)
plt.close()

# ---------- quick findings for the summary ----------
corr = df[numeric_cols].corr()["marks"].drop("marks").round(2)

print("Correlation of each feature with marks:")
print(corr)
print()

print("Average marks by department:")
print(
    df.groupby("department")["marks"]
    .mean()
    .round(2)
    .sort_values(ascending=False)
)
print()

print("All six plots saved successfully.")
print("Plot location:", PLOTS_DIR)
