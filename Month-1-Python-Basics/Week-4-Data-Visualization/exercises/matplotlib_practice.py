# practice with basic matplotlib plots

import matplotlib
matplotlib.use("Agg")  # lets the script save plots without opening a window
import matplotlib.pyplot as plt
import numpy as np

# line plot
x = np.arange(1, 8)
y = x ** 2
plt.figure()
plt.plot(x, y, marker="o", color="green")
plt.title("Line plot: square of numbers")
plt.xlabel("number")
plt.ylabel("square")
plt.grid(True)
plt.savefig("line_plot.png")
plt.close()

# bar chart
subjects = ["Maths", "Physics", "Chemistry", "English"]
average_marks = [72, 65, 70, 80]
plt.figure()
plt.bar(subjects, average_marks, color="orange")
plt.title("Bar chart: average marks")
plt.ylabel("marks")
plt.savefig("bar_chart.png")
plt.close()

# histogram
marks = np.random.normal(70, 10, 200)
plt.figure()
plt.hist(marks, bins=10, color="skyblue", edgecolor="black")
plt.title("Histogram of marks")
plt.xlabel("marks")
plt.ylabel("number of students")
plt.savefig("histogram.png")
plt.close()

# scatter plot
hours = np.random.uniform(1, 8, 50)
scores = 40 + hours * 6 + np.random.normal(0, 5, 50)
plt.figure()
plt.scatter(hours, scores, color="red")
plt.title("Scatter plot: study hours vs marks")
plt.xlabel("study hours")
plt.ylabel("marks")
plt.savefig("scatter_plot.png")
plt.close()

# pie chart
labels = ["Pass", "Fail"]
sizes = [78, 22]
plt.figure()
plt.pie(sizes, labels=labels, autopct="%1.0f%%")
plt.title("Pie chart: pass vs fail")
plt.savefig("pie_chart.png")
plt.close()

# subplots: two plots in one figure
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(x, y)
axes[0].set_title("Line")
axes[1].bar(subjects, average_marks)
axes[1].set_title("Bar")
plt.tight_layout()
plt.savefig("subplots.png")
plt.close()

print("saved 6 plots")