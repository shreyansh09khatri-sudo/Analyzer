# Titanic Survival Analysis Project

## 1. Project Overview
This project performs exploratory data analysis (EDA) on the Titanic passenger dataset using Python. It examines survival patterns by gender, passenger class, and age group. It also creates visualizations and saves a cleaned dataset and a text report.

## 2. Project Objectives
- Load and inspect the Titanic dataset.
- Identify missing values.
- Clean missing values in `Age`, `Fare`, and `Embarked`.
- Calculate passenger counts and overall survival percentage.
- Compare survival by gender, passenger class, and age group.
- Create charts and save the analysis results.

## 3. Dataset
**File required:** `train.csv`

Download it from the Kaggle Titanic competition:
https://www.kaggle.com/competitions/titanic/data

Place `train.csv` in the same folder as `titanic_analysis.py`.

Important columns:

| Column | Meaning |
|---|---|
| `Survived` | 0 = did not survive, 1 = survived |
| `Pclass` | Passenger class: 1, 2, or 3 |
| `Sex` | Passenger gender |
| `Age` | Passenger age |
| `Fare` | Ticket fare |
| `Embarked` | Port where the passenger boarded |

## 4. Tools and Libraries
- Python
- Pandas – data loading and manipulation
- NumPy – numerical operations
- Matplotlib – charts
- Seaborn – statistical visualizations
- OS – creating the output folder

## 5. Installation
Open the terminal in the project folder and run:

```bash
python -m pip install pandas numpy matplotlib seaborn
```

You can also create `requirements.txt` with:

```text
pandas
numpy
matplotlib
seaborn
```

Then install with:

```bash
python -m pip install -r requirements.txt
```

## 6. Folder Structure

```text
Titanic_Project/
│
├── titanic_analysis.py
├── train.csv
├── README.md
├── requirements.txt
│
└── outputs/
    ├── gender_survival.png
    ├── class_survival.png
    ├── age_survival.png
    ├── survival_count.png
    ├── correlation_heatmap.png
    ├── gender_class_analysis.png
    ├── cleaned_titanic_data.csv
    └── analysis_report.txt
```

The program creates the `outputs` folder and its result files automatically.

## 7. How to Run
1. Download `train.csv` from Kaggle.
2. Place it in the same folder as `titanic_analysis.py`.
3. Open the project folder in VS Code.
4. Open the VS Code terminal.
5. Install the required libraries.
6. Run:

```bash
python titanic_analysis.py
```

If the Python file is inside a different folder, run it using its correct path, for example:

```bash
python .venv/titanic_analysis.py
```

**Important:** The code uses `pd.read_csv("train.csv")`. Therefore, the terminal's current working directory must contain `train.csv`. Otherwise, change this line to the correct CSV path.

## 8. Analysis Performed

### A. Dataset Inspection
Displays the first five rows, dataset shape, column information, and missing-value counts.

### B. Data Cleaning
- Missing `Age` values are filled with the median age.
- Missing `Fare` values are filled with the median fare.
- Missing `Embarked` values are filled with the most frequent value (mode).

### C. Overall Survival Analysis
Calculates total passengers, survivors, non-survivors, and overall survival percentage.

### D. Survival by Gender
Calculates and visualizes survival percentages for each gender.

### E. Survival by Passenger Class
Compares survival percentages for first-, second-, and third-class passengers.

### F. Survival by Age Group
Groups passengers into Child, Teen, Adult, Middle Age, and Senior categories and compares their survival percentages.

### G. Survivor and Non-Survivor Count
Creates a count plot showing the number of passengers who survived and did not survive.

### H. Correlation Heatmap
Displays correlations between numerical columns.

### I. Gender and Class Comparison
Creates a chart comparing survival by gender within each passenger class.

## 9. Output Files

| File | Description |
|---|---|
| `gender_survival.png` | Survival rate by gender |
| `class_survival.png` | Survival rate by passenger class |
| `age_survival.png` | Survival rate by age group |
| `survival_count.png` | Survivor and non-survivor counts |
| `correlation_heatmap.png` | Correlation between numerical columns |
| `gender_class_analysis.png` | Survival by gender and passenger class |
| `cleaned_titanic_data.csv` | Cleaned dataset with age-group column |
| `analysis_report.txt` | Summary of passenger counts and survival rates |

## 10. Assumptions and Limitations
- Missing `Age` and `Fare` values are replaced with their medians.
- Missing `Embarked` values are replaced with the mode.
- Age groups use the ranges defined in the Python code.
- This project performs descriptive analysis; it does not train a machine-learning prediction model.
- Charts and correlations show patterns, not proof of cause and effect.
- Results depend on the version of `train.csv` used.

## 11. Conclusion
This project demonstrates how Python can be used to load, inspect, clean, analyze, and visualize a real-world dataset. It compares survival outcomes by gender, passenger class, and age group, and saves charts, a cleaned dataset, and a text report.

## 12. References
- Kaggle Titanic Dataset: https://www.kaggle.com/competitions/titanic/data
- Pandas Documentation: https://pandas.pydata.org/docs/
- NumPy Documentation: https://numpy.org/doc/
- Matplotlib Documentation: https://matplotlib.org/stable/
- Seaborn Documentation: https://seaborn.pydata.org/

---

**Project:** Titanic Survival Analysis  
**Project Type:** Python Data Analysis and Visualization  
**Dataset Source:** Kaggle Titanic Competition
