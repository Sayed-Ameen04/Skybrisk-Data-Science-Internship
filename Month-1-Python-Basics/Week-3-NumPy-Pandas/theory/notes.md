# Week 3 notes: NumPy and Pandas

## NumPy arrays
- An array holds items of the same type and is faster than a list:
  np.array([1, 2, 3])
- Useful: np.zeros(), np.arange(), np.linspace(), .shape, .mean(), .std()
- Operations work on the whole array at once: a + b, a * 2, a ** 2
- Boolean filtering: marks[marks > 80]
- 2D arrays have rows and columns, and axis=0 means down the columns,
  axis=1 means across the rows

## Broadcasting
- NumPy can combine arrays of different shapes if they are compatible
- Example: scores + 5 adds 5 to every element
- Example: a 2D array + a 1D array of the same width adds it to every row

## Pandas Series
- A one-dimensional labelled array: pd.Series([10, 20, 30], index=["a", "b", "c"])

## Pandas DataFrame
- A table with rows and columns
- Create from a dictionary or load with pd.read_csv()
- Quick checks: .head(), .shape, .info(), .describe()

## Indexing
- df["col"] gives one column, df[["a", "b"]] gives several
- df.loc[2] selects by label, df.iloc[0:3] selects by position
- Filtering: df[df["marks"] > 75], combine with & and | (use brackets)

## Missing values
- .isna().sum() counts them
- .dropna() removes rows with missing values
- .fillna(value) replaces them

## Grouping
- df.groupby("department")["marks"].mean() gives the average for each group
- .agg() can calculate several things at once