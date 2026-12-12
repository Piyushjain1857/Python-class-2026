# UNIT 4: Data Processing & Practical Applications
# CSE101 - Practice Questions and Solutions

# 4.23 (5 marks)
# Write a Python program using NumPy to store daily temperatures
# [31, 35, 29, 33, 38, 36, 30] in °C.
# - Display maximum, minimum and mean temperature.
# - Display temperatures above the mean.
# - Convert all temperatures to °F using F = C * 9/5 + 32.

import numpy as np

temp = np.array([31, 35, 29, 33, 38, 36, 30])
print("Maximum:", np.max(temp))
print("Minimum:", np.min(temp))
print("Mean:", np.mean(temp))
print("Above mean:", temp[temp > np.mean(temp)])
print("Fahrenheit:", temp * 9 / 5 + 32)


# 4.24 (5 marks)
# Create a NumPy array of 6 evenly spaced values from 0 to 50.
# - Display the last two elements using slicing.
# - Display the array in reverse order.
# - Add 5 to every element using a vectorized operation.

import numpy as np

arr = np.linspace(0, 50, 6)
print("Last two:", arr[-2:])
print("Reverse:", arr[::-1])
print("After adding 5:", arr + 5)


# 4.25 (5 marks)
# Store marks of three students in four subjects in a 2-D NumPy array:
# [70, 65, 80, 90], [55, 60, 45, 70], [88, 92, 79, 85].
# - Find total of each student and average of each subject.
# - Find the highest mark in the array.
# - Extract the last two subjects of the second student using slicing.

import numpy as np

marks = np.array([[70, 65, 80, 90], [55, 60, 45, 70], [88, 92, 79, 85]])
print("Student totals:", np.sum(marks, axis=1))
print("Subject averages:", np.mean(marks, axis=0))
print("Highest mark:", np.max(marks))
print("Second student, last two subjects:", marks[1, -2:])


# 4.26 (5 marks)
# Create a Pandas DataFrame using the following data:
# Product   Category      Price   Qty
# Pen       Stationery    10      200
# Notebook  Stationery    60      120
# Mouse     Electronics   450     25
# Keyboard  Electronics   900     15
# Bag       Accessories   1200    10
# - Add Amount = Price * Qty.
# - Display rows in descending order of Amount.
# - Find total Amount of each category using groupby().

import pandas as pd

df = pd.DataFrame(
    {
        "Product": ["Pen", "Notebook", "Mouse", "Keyboard", "Bag"],
        "Category": ["Stationery","Stationery","Electronics","Electronics","Accessories",],
        "Price": [10, 60, 450, 900, 1200],
        "Qty": [200, 120, 25, 15, 10],
    }
)
df["Amount"] = df["Price"] * df["Qty"]
print(df.sort_values("Amount", ascending=False))
print(df.groupby("Category")["Amount"].sum())


# 4.27 (5 marks)
# Create a Pandas DataFrame using the following data:
# Name     Course   Marks
# Kiran    BCA      72
# Divya    B.Tech   88
# Arjun    BCA      54
# Fatima   B.Tech   91
# Joseph   B.Sc     67
# - Display students who scored less than 70.
# - Add a column Final equal to Marks plus 5 grace marks.
# - Find highest marks in each course using groupby().

import pandas as pd

df = pd.DataFrame(
    {
        "Name": ["Kiran", "Divya", "Arjun", "Fatima", "Joseph"],
        "Course": ["BCA", "B.Tech", "BCA", "B.Tech", "B.Sc"],
        "Marks": [72, 88, 54, 91, 67],
    }
)
print(df[df["Marks"] < 70])
df["Final"] = df["Marks"] + 5
print(df)
print(df.groupby("Course")["Marks"].max())


# 4.28 (5 marks)
# Draw a Matplotlib bar chart of library books issued each day.
# Day:   Mon Tue Wed Thu Fri
# Books: 45  60  38  52  70
# Use a different colour for each bar, title and axis labels.

import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
books = [45, 60, 38, 52, 70]
plt.figure()
plt.bar(days, books, color=["red", "blue", "green", "orange", "purple"])
plt.title("Library Books Issued")
plt.xlabel("Day")
plt.ylabel("Number of Books")
plt.show()


# 4.29 (5 marks)
# Draw a Matplotlib pie chart of monthly expenses:
# Rent Rs.8000, Food Rs.5000, Travel Rs.2000,
# Books Rs.1500 and Other Rs.1500.
# Show percentages and separate the largest slice.

import matplotlib.pyplot as plt

labels = ["Rent", "Food", "Travel", "Books", "Other"]
expenses = [8000, 5000, 2000, 1500, 1500]
plt.figure()
plt.pie(expenses, labels=labels, autopct="%1.1f%%", explode=[0.1, 0, 0, 0, 0])
plt.title("Monthly Expenses")
plt.show()


# 4.30 (5 marks)
# Draw a histogram of marks [35, 42, 48, 51, 55, 58, 61, 63,
# 64, 67, 72, 75, 78, 84, 93] with intervals of 10 from 30 to 100.
# Add a title and axis labels. Which interval has the most students?

import matplotlib.pyplot as plt

marks = [35, 42, 48, 51, 55, 58, 61, 63, 64, 67, 72, 75, 78, 84, 93]
plt.figure()
plt.hist(marks, bins=range(30, 101, 10), edgecolor="black")
plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.xticks(range(30, 101, 10))
plt.show()
# Answer: The 60-70 interval has the most students (4).


# 4.31 (5 marks)
# Draw a scatter plot with a title and axis labels.
# Study hours: 1  2  3  4  5  6
# Marks:       40 48 55 61 72 80
# What does the plot suggest?

import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6]
marks = [40, 48, 55, 61, 72, 80]
plt.figure()
plt.scatter(hours, marks)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
# Answer: There is a positive correlation: marks tend to increase
# as study hours increase.


# 4.32 (5 marks)
# Draw quarterly sales of two branches as two lines on the same chart.
# Sales (Rs. lakh)   Q1  Q2  Q3  Q4
# Delhi              40  55  48  62
# Mumbai             50  45  60  58
# Use different markers, a legend, a title and axis labels.

import matplotlib.pyplot as plt

quarters = ["Q1", "Q2", "Q3", "Q4"]
delhi = [40, 55, 48, 62]
mumbai = [50, 45, 60, 58]
plt.figure()
plt.plot(quarters, delhi, marker="o", label="Delhi")
plt.plot(quarters, mumbai, marker="s", label="Mumbai")
plt.title("Quarterly Sales")
plt.xlabel("Quarter")
plt.ylabel("Sales (Rs. lakh)")
plt.legend()
plt.show()


# 4.33
# Draw box plots of both sections on the same chart.
# Section A: 45, 52, 58, 60, 65, 70, 88
# Section B: 50, 55, 57, 62, 64, 66, 68
# Which section has the higher median, and which is more spread out?

import matplotlib.pyplot as plt

section_a = [45, 52, 58, 60, 65, 70, 88]
section_b = [50, 55, 57, 62, 64, 66, 68]
plt.figure()
plt.boxplot([section_a, section_b])
plt.xticks([1, 2], ["Section A", "Section B"])
plt.title("Marks of Both Sections")
plt.xlabel("Section")
plt.ylabel("Marks")
plt.show()
# Answer: Section B has the higher median (62 vs 60).
# Section A is more spread out (range 43 vs 18, and larger IQR).
