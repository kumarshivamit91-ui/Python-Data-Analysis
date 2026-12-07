import pandas as pd
from pathlib import Path

csv_path = Path(__file__).resolve().parent / "students.csv"
charts_dir = Path(__file__).resolve().parent.parent / "charts"
charts_dir.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(csv_path)
print(df)

print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nDataset Description:")
print(df.describe())

print("\nSubject-wise Average marks:")
print(df['Math'].mean())
print(df['Science'].mean())
print(df['English'].mean())

print("\nMaximum marks of Science:")
print(df['Science'].max())

print("\nMinimum marks of English:")
print(df['English'].min())

print("\nHighest marks in Each Subject:")
math_topper = df.loc[df["Math"].idxmax()]
science_topper = df.loc[df["Science"].idxmax()]
english_topper = df.loc[df["English"].idxmax()]

print("Math Topper:")
print(math_topper)

print("Science Topper:")
print(science_topper)

print("English Topper:")
print(english_topper)

df['Total'] = df['Math'] + df['Science'] + df['English']
df["percentage"] = (df['Total'] / 300) * 100

topper = df.loc[df["percentage"].idxmax()]

print("\nOverall Topper:")
print("Name:", topper["Student"])
print("Total Marks:", topper["Total"])
print("Percentage:", topper["percentage"])


import matplotlib.pyplot as plt
import seaborn as sns

subjects = ['Math', 'Science', 'English']
averages = [
    df['Math'].mean(),
    df['Science'].mean(),
    df['English'].mean()
]

plt.bar(subjects, averages, color=['blue', 'green', 'orange'])
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.savefig(charts_dir / "subject_averages.png")
plt.show()

plt.scatter(df['Math'], df['Science'], color='red')
plt.title("Math vs Science Marks")
plt.xlabel("Math Marks")
plt.ylabel("Science Marks")
plt.savefig(charts_dir / "math_science_scatter.png")
plt.show()


correlation = df[['Math', 'Science', 'English', 'Attendance']].corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title("Student Correlation Heatmap")
plt.savefig(charts_dir / "student_correlation.png")
plt.show()

print("\n--- Data Analysis Insights ---")
print("Total Students:", len(df))
print("Average Attendance:", df["Attendance"].mean())
