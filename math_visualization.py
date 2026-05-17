import numpy as np
import matplotlib.pyplot as plt

# Task 1 — Mathematical Function Visualization

x = np.linspace(-10, 10, 200)

y1 = x
y2 = x**2
y3 = np.sin(x)
y4 = np.exp(-0.1 * x) * np.cos(x)

plt.figure(figsize=(10, 6))

plt.plot(x, y1, label='y = x', linestyle='-')
plt.plot(x, y2, label='y = x²', linestyle='--')
plt.plot(x, y3, label='y = sin(x)', linestyle=':')
plt.plot(x, y4, label='y = e^(-0.1x) * cos(x)', linestyle='-.')

plt.title('Mathematical Function Visualization')
plt.xlabel('x values')
plt.ylabel('y values')
plt.legend()
plt.grid(True)

plt.savefig('function_plot.png')
plt.close()

# Task 2 — Your Own Equation

# Mixed equation using cubic and trigonometric functions
x2 = np.linspace(-10, 10, 400)

y = 0.03 * x2**3 - 0.4 * x2**2 + np.sin(x2) + 2

plt.figure(figsize=(10, 6))

plt.plot(x2, y)

plt.title('Custom Mathematical Equation')
plt.xlabel('x values')
plt.ylabel('y values')
plt.grid(True)

plt.savefig('own_equation.png')
plt.close()

# Task 3 — Student Score Data Visualization

students = ["S1", "S2", "S3", "S4", "S5",
            "S6", "S7", "S8", "S9", "S10"]

midterm = np.array([85, 72, 90, 66, 78, 92, 60, 74, 88, 95])
final = np.array([80, 70, 94, 68, 75, 90, 65, 72, 84, 96])

total = 0.4 * midterm + 0.6 * final

# A. Scatter Plot

plt.figure(figsize=(8, 6))

plt.scatter(midterm, final)

plt.title('Midterm vs Final Scores')
plt.xlabel('Midterm Scores')
plt.ylabel('Final Scores')
plt.grid(True)

plt.savefig('score_scatter.png')
plt.close()

# B. Histogram

plt.figure(figsize=(8, 6))

plt.hist(total, bins=5)

plt.title('Distribution of Total Scores')
plt.xlabel('Total Scores')
plt.ylabel('Frequency')
plt.grid(True)

plt.savefig('score_histogram.png')
plt.close()

# C. Bar Chart

plt.figure(figsize=(10, 6))

plt.bar(students, total)

plt.title('Student Total Scores')
plt.xlabel('Students')
plt.ylabel('Total Score')
plt.grid(True)

plt.savefig('score_bar_chart.png')
plt.close()

# Task 4 — Best-Fit Line / Simple Prediction

slope, intercept = np.polyfit(midterm, final, 1)

prediction_line = slope * midterm + intercept

plt.figure(figsize=(8, 6))

plt.scatter(midterm, final, label='Actual Scores')
plt.plot(midterm, prediction_line, label='Best-Fit Line')

plt.title('Midterm vs Final Score Prediction')
plt.xlabel('Midterm Scores')
plt.ylabel('Final Scores')
plt.legend()
plt.grid(True)

plt.savefig('score_prediction.png')
plt.close()

# Prediction examples

prediction_50 = slope * 50 + intercept
prediction_75 = slope * 75 + intercept
prediction_100 = slope * 100 + intercept

print("Predicted final score for midterm 50:", prediction_50)
print("Predicted final score for midterm 75:", prediction_75)
print("Predicted final score for midterm 100:", prediction_100)
