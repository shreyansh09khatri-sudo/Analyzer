# ==========================================
# TITANIC SURVIVAL ANALYSIS PROJECT
# Python Data Analysis and Visualization
# ==========================================

# 1. Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 2. Create Output Folder

os.makedirs("outputs", exist_ok=True)

# 3. Load Dataset

df = pd.read_csv("train.csv")

print("\n========== TITANIC DATASET ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
df.info()

# 4. Check Missing Values

print("\nMissing Values:")
print(df.isnull().sum())

# 5. Data Cleaning

df["Age"] = df["Age"].fillna(df["Age"].median())

df["Fare"] = df["Fare"].fillna(df["Fare"].median())

df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# 6. Overall Survival Analysis

total_passengers = len(df)

survivors = df["Survived"].sum()

not_survived = total_passengers - survivors

survival_percentage = (
    survivors / total_passengers
) * 100

print("\n========== SURVIVAL RESULT ==========")

print("Total Passengers:", total_passengers)
print("Survivors:", survivors)
print("Not Survived:", not_survived)

print("Survival Percentage:",
      round(survival_percentage, 2), "%")

# 7. Survival Analysis by Gender

gender_survival = (
    df.groupby("Sex")["Survived"].mean() * 100
)

print("\nSurvival by Gender:")
print(gender_survival)

plt.figure(figsize=(7, 5))

sns.barplot(
    data=df,
    x="Sex",
    y="Survived",
    errorbar=None
)

plt.title("Survival Rate by Gender")
plt.xlabel("Gender")
plt.ylabel("Survival Percentage")
plt.savefig("outputs/gender_survival.png")
plt.show()

# 8. Survival Analysis by Passenger Class

class_survival = (
    df.groupby("Pclass")["Survived"].mean() * 100
)

print("\nSurvival by Passenger Class:")
print(class_survival)

plt.figure(figsize=(7, 5))

sns.barplot(
    data=df,
    x="Pclass",
    y="Survived",
    errorbar=None
)

plt.title("Survival Rate by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Percentage")
plt.savefig("outputs/class_survival.png")
plt.show()

# 9. Survival Analysis by Age

df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 12, 18, 35, 60, 100],
    labels=[
        "Child",
        "Teen",
        "Adult",
        "Middle Age",
        "Senior"
    ],
    include_lowest=True
)

age_survival = (
    df.groupby("AgeGroup", observed=False)["Survived"].mean() * 100
)

print("\nSurvival by Age Group:")
print(age_survival)

plt.figure(figsize=(9, 5))

sns.barplot(
    x=age_survival.index.astype(str),
    y=age_survival.values
)

plt.title("Survival Rate by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Survival Percentage")
plt.xticks(rotation=20)

plt.tight_layout()
plt.savefig("outputs/age_survival.png")
plt.show()

# 10. Survivors and Non-Survivors Count

plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="Survived")

plt.title("Survivors and Non-Survivors")
plt.xlabel("0 = Not Survived, 1 = Survived")
plt.ylabel("Number of Passengers")

plt.savefig("outputs/survival_count.png")
plt.show()

# 11. Correlation Heatmap

plt.figure(figsize=(10, 7))

numeric_df = df.select_dtypes(include=np.number)

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Titanic Correlation Heatmap")

plt.tight_layout()
plt.savefig("outputs/correlation_heatmap.png")
plt.show()

# 12. Survival Analysis by Gender and Class

plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="Pclass",
    y="Survived",
    hue="Sex",
    errorbar=None
)

plt.title("Survival by Gender and Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate")

plt.tight_layout()
plt.savefig("outputs/gender_class_analysis.png")
plt.show()

# 13. Save Cleaned Dataset

df.to_csv("outputs/cleaned_titanic_data.csv", index=False)

# 14. Save Final Report

with open(
    "outputs/analysis_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("TITANIC SURVIVAL ANALYSIS REPORT\n")

    file.write("===============================\n\n")

    file.write(
        f"Total Passengers: {total_passengers}\n"
    )

    file.write(
        f"Total Survivors: {survivors}\n"
    )

    file.write(
        f"Not Survived: {not_survived}\n"
    )

    file.write(
        f"Survival Percentage: {survival_percentage:.2f}%\n"
    )

    file.write("\nSurvival by Gender:\n")
    file.write(gender_survival.to_string())

    file.write("\n\nSurvival by Class:\n")
    file.write(class_survival.to_string())

    file.write("\n\nSurvival by Age:\n")
    file.write(age_survival.to_string())

# 15. Final Conclusion

print("\n========== PROJECT CONCLUSION ==========")

print("1. Titanic dataset successfully analyzed.")

print("2. Missing values successfully handled.")

print("3. Survival by gender analyzed.")

print("4. Survival by passenger class analyzed.")

print("5. Survival by age group analyzed.")

print("6. All graphs successfully generated.")

print("\nAll Results Saved in OUTPUTS Folder.")

print("\nPROJECT COMPLETED SUCCESSFULLY!")