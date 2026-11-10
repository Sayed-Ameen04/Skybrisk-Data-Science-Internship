# practice with pandas Series, DataFrames, indexing and groupby

import pandas as pd

# Series
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s)
print("value at b:", s["b"])

# DataFrame
data = {
    "name": ["Asha", "Ravi", "Priya", "Neha", "Karan", "Divya"],
    "department": ["CS", "ME", "CS", "EE", "ME", "EE"],
    "marks": [88, 55, 93, 76, 48, 81],
    "attendance": [92, 70, 95, 88, 65, 91],
}
df = pd.DataFrame(data)
print(df)
print(df.head(3))
print(df.info())
print(df.describe())

# selecting columns and rows
print(df["name"])
print(df[["name", "marks"]])
print(df.loc[2])
print(df.iloc[0:3, 0:2])

# filtering
print(df[df["marks"] > 75])
print(df[(df["department"] == "CS") & (df["marks"] > 90)])

# adding a new column
df["passed"] = df["marks"] >= 60
print(df)

# sorting
print(df.sort_values("marks", ascending=False))

# groupby
print(df.groupby("department")["marks"].mean())
print(df.groupby("department").agg({"marks": ["mean", "max"], "attendance": "mean"}))

# missing values
df2 = pd.DataFrame({"x": [1, 2, None, 4], "y": [5, None, 7, 8]})
print(df2.isna().sum())
print(df2.dropna())
print(df2.fillna(0))