# Week 4 notes: data visualization with Matplotlib and Seaborn

## Matplotlib basics
- import matplotlib.pyplot as plt
- Main plot types:
  - plt.plot(): line plot, good for trends
  - plt.bar(): bar chart, good for comparing categories
  - plt.hist(): histogram, shows how values are spread
  - plt.scatter(): scatter plot, shows the relationship between two variables
  - plt.pie(): pie chart, shows parts of a whole
- Always add plt.title(), plt.xlabel() and plt.ylabel()
- plt.savefig("name.png") saves the plot, plt.show() displays it
- plt.subplots(2, 2) creates several plots in one figure, and
  plt.tight_layout() stops them overlapping

## Seaborn
- Built on top of Matplotlib, with nicer defaults and works directly with
  DataFrames
- import seaborn as sns
- sns.histplot(): histogram with an optional density curve (kde=True)
- sns.scatterplot(): scatter plot, and hue= colours the points by category
- sns.boxplot(): shows median, spread and outliers for each category
- sns.heatmap(df.corr(), annot=True): colour grid of correlations
- sns.pairplot(): scatter plots of every pair of columns, with histograms
  on the diagonal
- sns.regplot(): scatter plot with a trend line

## Correlation
- df.corr() gives a number between -1 and 1 for each pair of columns
- Close to 1 means they increase together, close to -1 means one goes up
  while the other goes down, close to 0 means no linear relationship
- Correlation does not mean one thing causes the other