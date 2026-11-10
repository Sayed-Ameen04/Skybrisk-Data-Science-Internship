# Week 3 summary

This week I learned NumPy and Pandas for working with data: NumPy arrays,
operations, broadcasting, and Pandas Series, DataFrames, indexing and
grouping.

## What I learned
- NumPy arrays are faster than lists and do maths on the whole array at once.
- Broadcasting lets me add a single number, or a row, to every element of a
  2D array without writing a loop.
- A Pandas DataFrame is like a table. I can pick columns with df["col"],
  filter rows with conditions, and use loc and iloc for selecting.
- isna().sum() shows missing values, dropna() removes them and fillna()
  replaces them.
- groupby() lets me calculate averages for each category in one line.

## Programs I made
1. numpy_practice.py: arrays, statistics, 2D arrays and broadcasting
2. pandas_practice.py: Series, DataFrames, filtering, sorting, groupby and
   missing values
3. clean_and_aggregate.py (client project): cleans and summarises a student
   performance dataset

## Client project
The dataset has 25 students with study hours, attendance, sleep hours and
marks. The script does these steps:
1. Loads the CSV and checks the shape and missing values
2. Removes the repeated student (25 rows became 24)
3. Removes rows with missing values (24 rows became 20)
4. Calculates the overall averages (average marks were 70.4)
5. Groups by department and calculates the average of every column
6. Counts pass and fail students (13 pass, 7 fail) and finds the top 3
7. Checks the correlation between study hours and marks, which is very
   strong
8. Saves the clean data to cleaned_student_data.csv for next week

Computer students had the highest average marks (89.0) and Mechanical the
lowest (57.0), and the Computer group also had the most study hours.

## Problems I ran into
My first attempt at drop_duplicates() did not remove anything. The repeated
student had a different student_id, so the rows were not exactly the same.
I fixed it by using the subset option and comparing only name, department,
study hours, attendance and marks.

## What I would improve
Instead of dropping every row with missing values, I could fill them with
the column average using fillna(), so I do not lose data. I also want to
try the same project with a bigger real dataset.