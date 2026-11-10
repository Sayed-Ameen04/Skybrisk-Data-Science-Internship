# Week 4 summary

This week I learned data visualization with Matplotlib and Seaborn, and
used them to build a dashboard for the student dataset I cleaned in week 3.

## What I learned
- Matplotlib draws the basic plots: line, bar, histogram, scatter and pie.
  Every plot should have a title and axis labels.
- plt.subplots() puts several plots in one figure, and tight_layout() stops
  them from overlapping.
- Seaborn works directly with DataFrames and looks better by default. I used
  histplot, scatterplot, boxplot, heatmap, pairplot and regplot.
- hue= colours the points by a category, which makes it easy to compare
  groups in one plot.
- A correlation heatmap shows which features move together.

## Programs I made
1. matplotlib_practice.py: line, bar, histogram, scatter, pie and subplots
2. seaborn_practice.py: histplot, scatterplot, boxplot, heatmap and pairplot
3. dashboard.py (client project): six visualizations of the student data

## Client project
The script loads cleaned_student_data.csv (20 students) and creates:
1. Histograms of study hours, attendance, sleep hours and marks
2. Scatter plots of each feature against marks, coloured by department
3. A correlation heatmap
4. A pairplot of all features
5. A department comparison (average marks and study hours)
6. A final 2x2 dashboard combining the most useful charts

## What the plots showed
- Study hours, attendance and sleep hours all have a very strong positive
  correlation with marks (1.00, 0.99 and 0.96).
- Computer students had the highest average marks (89.0) and Mechanical the
  lowest (57.0).
- The features are also strongly correlated with each other, so students who
  study more also tend to attend more and sleep more.
- This is a small dataset (20 rows), so the correlations look stronger than
  they probably would with real data. Also, correlation does not prove that
  more study hours cause higher marks.

## Problems I ran into
My first run gave an error because the plots folder did not exist, since
savefig will not create folders. I created the folder first. I also had to
use tight_layout(), because the titles overlapped in the 2x2 figure.

## What I would improve
I want to try a larger real dataset, add a pass/fail comparison, and make
the dashboard interactive with a library like Plotly.