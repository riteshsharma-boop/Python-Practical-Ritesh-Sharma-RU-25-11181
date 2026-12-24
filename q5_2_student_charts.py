# Name: <Your Name>
# Roll Number: <Your Roll Number>
# Unit: 5
# Question Number: 5.2 - Multi-Chart Student Performance Report

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def assign_grade(pct):
    if pct >= 85:
        return "A"
    elif pct >= 70:
        return "B"
    elif pct >= 55:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"

def main():
    np.random.seed(42)
    subjects = ["Python", "Maths", "DBMS", "OS", "DSA"]
    data = {
        "Student": [f"S{i:02d}" for i in range(1, 25)],
    }
    for sub in subjects:
        data[sub] = np.random.randint(35, 98, size=24)

    df = pd.DataFrame(data)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(assign_grade)

    # Chart 1: Bar Chart of Subject Averages
    subj_avg = df[subjects].mean()
    plt.figure(figsize=(8, 5))
    bars = plt.bar(subj_avg.index, subj_avg.values, color=["#4c72b0", "#55a868", "#c44e52", "#8172b2", "#ccb974"])
    for bar in bars:
        y = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, y + 1, f"{y:.1f}", ha="center", va="bottom", fontweight="bold")
    plt.title("Average Marks per Subject")
    plt.xlabel("Subject")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("subject_averages_bar.png", dpi=150)
    plt.close()

    # Chart 2: Pie Chart of Grade Distribution
    grade_counts = df["Grade"].value_counts().sort_index()
    explode = [0.08 if g == grade_counts.idxmax() else 0 for g in grade_counts.index]
    plt.figure(figsize=(6, 6))
    plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%", explode=explode, startangle=140)
    plt.title("Grade Distribution")
    plt.tight_layout()
    plt.savefig("grade_distribution_pie.png", dpi=150)
    plt.close()

    # Chart 3: Histogram of Overall Percentages
    plt.figure(figsize=(8, 5))
    plt.hist(df["Percentage"], bins=8, color="#4c72b0", edgecolor="black", alpha=0.8)
    plt.title("Distribution of Overall Percentages")
    plt.xlabel("Percentage")
    plt.ylabel("Number of Students")
    plt.grid(axis="y", linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("percentage_histogram.png", dpi=150)
    plt.close()

    print("Saved subject_averages_bar.png, grade_distribution_pie.png, and percentage_histogram.png.")

if __name__ == "__main__":
    main()
