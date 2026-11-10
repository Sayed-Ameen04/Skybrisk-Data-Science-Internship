# practice with seaborn plots
# note: sns.load_dataset needs internet, so I build a small dataset myself

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

np.random.seed(1)
n = 100
df = pd.DataFrame({
    "bill": np.random.uniform(10, 60, n).round(2),
    "size": np.random.randint(1, 6, n),
    "day": np.random.choice(["Thu", "Fri", "Sat", "Sun"], n),
})
df["tip"] = (df["bill"] * 0.15 + np.random.normal(0, 1.5, n)).round(2)

sns.set_theme(style="whitegrid")

# histogram with density curve
plt.figure()
sns.histplot(df["bill"], kde=True)
plt.title("Distribution of bill")
plt.savefig("sns_histplot.png")
plt.close()

# scatter plot
plt.figure()
sns.scatterplot(data=df, x="bill", y="tip", hue="day")
plt.title("Bill vs tip")
plt.savefig("sns_scatter.png")
plt.close()

# box plot
plt.figure()
sns.boxplot(data=df, x="day", y="bill")
plt.title("Bill by day")
plt.savefig("sns_boxplot.png")
plt.close()

# heatmap of correlations
plt.figure()
sns.heatmap(df[["bill", "tip", "size"]].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation heatmap")
plt.savefig("sns_heatmap.png")
plt.close()

# pairplot
sns.pairplot(df[["bill", "tip", "size"]])
plt.savefig("sns_pairplot.png")
plt.close()

print("saved 5 plots")