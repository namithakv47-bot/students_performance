import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path = "StudentsPerformance.csv"
df = pd.read_csv(file_path)

print("First 5 rows:")
print(df.head())
print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())
df.columns = df.columns.str.replace(" ", "_")
df['average_score'] = df[['math_score', 'reading_score', 'writing_score']].mean(axis=1)

print("\nUpdated Data:")
print(df.head())
print("\nStatistics:")
print(df.describe())

avg_math = np.mean(df['math_score'])
print(f"\nAverage Math Score (NumPy): {avg_math}")
plt.figure()

plt.hist(df['average_score'], bins=10)
plt.title("Distribution of Average Scores")
plt.xlabel("Average Score")
plt.ylabel("Number of Students")
plt.show()


gender_avg = df.groupby('gender')['average_score'].mean()
plt.figure()
gender_avg.plot(kind='bar')
plt.title("Average Score by Gender")
plt.xlabel("Gender")
plt.ylabel("Average Score")
plt.show()


plt.figure()
plt.scatter(df['math_score'], df['reading_score'])
plt.title("Math Score vs Reading Score")
plt.xlabel("Math Score")
plt.ylabel("Reading Score")
plt.show()