# dataset cleaning and aggregation - week 3 client project
# dataset: student performance (study hours, attendance, sleep and marks)

import numpy as np
import pandas as pd

# step 1: load the data
df = pd.read_csv("data/student_performance.csv")

print("First 5 rows:")
print(df.head())
print()
print("Shape at start:", df.shape)
print()

# step 2: check missing values
print("Missing values in each column:")
print(df.isna().sum())
print()

# step 3: remove duplicates
# student_id is different for the repeated student, so I check the other columns
df = df.drop_duplicates(subset=["name", "department", "study_hours", "attendance", "marks"])
print("Shape after removing duplicates:", df.shape)

# step 4: remove rows with missing values
df = df.dropna()
print("Shape after removing missing values:", df.shape)
print()

# step 5: calculate averages
print("Overall averages:")
print("Average marks:", round(df["marks"].mean(), 2))
print("Average study hours:", round(df["study_hours"].mean(), 2))
print("Average attendance:", round(df["attendance"].mean(), 2))
print("Average sleep hours:", round(df["sleep_hours"].mean(), 2))
print()

# step 6: group by department
dept_avg = df.groupby("department")[["study_hours", "attendance", "sleep_hours", "marks"]].mean().round(2)
print("Average by department:")
print(dept_avg)
print()

dept_count = df.groupby("department")["student_id"].count()
print("Students per department:")
print(dept_count)
print()

# step 7: a few extra things with numpy and pandas
df["result"] = np.where(df["marks"] >= 60, "Pass", "Fail")
print("Pass / Fail count:")
print(df["result"].value_counts())
print()

top3 = df.sort_values("marks", ascending=False).head(3)
print("Top 3 students:")
print(top3[["name", "department", "marks"]])
print()

print("Correlation of study hours and marks:", round(df["study_hours"].corr(df["marks"]), 2))

# step 8: save the clean data (I will use this file in week 4)
df.to_csv("data/cleaned_student_data.csv", index=False)
print()
print("Cleaned data saved to data/cleaned_student_data.csv")    