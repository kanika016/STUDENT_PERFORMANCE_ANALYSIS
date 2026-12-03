
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("STUDENT_DATA.csv")
subjects = [
    "ENGLISH",
    "PYTHON PROGRAMMING",
    "JAVA PROGRAMMING",
    "C PROGRAMMING",
    "OPERATING SYSTEM",
    "MATHEMATICS"
]
print("\n===== STUDENT DETAILS =====")
print(df)
df["TOTAL"] = df[subjects].sum(axis=1)
df["AVERAGE"] = df["TOTAL"] / len(subjects)
df["RESULT"] = df[subjects].ge(40).all(axis=1).map({
    True: "PASS",
    False: "FAIL"
})
print("\n===== FINAL STUDENT RESULTS =====")
print(df)
topper = df.loc[df["TOTAL"].idxmax()]
print("\n===== TOPPER DETAILS =====")
print("NAME:", topper["NAME"])
print("TOTAL MARKS:", topper["TOTAL"])
print("AVERAGE:", round(topper["AVERAGE"], 2)
class_average = df["AVERAGE"].mean()
print("\nCLASS AVERAGE:", round(class_average, 2))
print("\n===== PASS AND FAIL COUNT =====")
print(df["RESULT"].value_counts())
pass_count = (df["RESULT"] == "PASS").sum()
total_students = len(df)
pass_percentage = (pass_count / total_students) * 100
print("PASS PERCENTAGE:", round(pass_percentage, 2), "%")
print("\n===== SUBJECT-WISE AVERAGE =====")
print(df[subjects].mean())
print("\n===== MARKS ANALYSIS =====")
print("HIGHEST TOTAL:", df["TOTAL"].max())
print("LOWEST TOTAL:", df["TOTAL"].min())
df.to_csv("student_results.csv", index=False)
print("\nANALYSED DATA SAVED SUCCESSFULLY!")
plt.figure(figsize=(10, 6))

plt.bar(df["NAME"], df["TOTAL"])

plt.xlabel("STUDENT NAME")
plt.ylabel("TOTAL MARKS")
plt.title("STUDENT PERFORMANCE ANALYSIS")
plt.show()
subject_average = df[subjects].mean()

plt.figure(figsize=(12, 6))

plt.bar(subjects, subject_average)

plt.xlabel("SUBJECTS")
plt.ylabel("AVERAGE MARKS")
plt.title("SUBJECT-WISE PERFORMANCE")

plt.xticks(rotation=30, ha="right")
plt.tight_layout()

plt.show()

result_counts = df["RESULT"].value_counts()

plt.figure(figsize=(6, 6))

plt.pie(
    result_counts,
    labels=result_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("PASS AND FAIL PERCENTAGE")

plt.show()

print("\n===== PROJECT COMPLETED SUCCESSFULLY =====")

