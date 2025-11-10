# Project1
# 📈 Statistical Analysis of a Sample Dataset

This script performs **descriptive statistical analysis** on a small sample dataset using **NumPy** and **Pandas**.  
The dataset includes personal information such as *Name*, *Age*, *Height*, *Weight*, *Gender*, and more.

---

## 🧩 Dataset Overview

The dataset contains the following columns:

| Column | Description |
|:--------|:-------------|
| **Name** | Person’s name |
| **Age** | Age in years |
| **Height** | Height in centimeters |
| **Weight** | Weight in kilograms |
| **Gender** | Male or Female |
| **Hobby** | Personal hobby |
| **City** | City of residence |
| **Education** | Education level |
| **MaritalStatus** | Marital status |

---

## 🧮 Statistical Functions

The script defines several custom functions to calculate and display key statistical measures for numeric columns:

### 1. **Median**
```python
def data_median(data, column):
    return f'{column}: {np.median(data[column])}'
```

# Project2
# 📊 Monthly Income Data Analysis

This script analyzes individuals’ monthly income data using **NumPy**, **Pandas**, **Matplotlib**, and **SciPy**.  
It reads data from `data.csv` and generates two visualizations showing both **average income per person** and **monthly income trends**.

---

## 🧩 Steps Overview

1. **Load the Dataset**  
   The dataset is imported from `exercise_2/data/data.csv`.

2. **Calculate Average Income per Person**  
   - Columns containing the keyword `"income"` are selected.  
   - The mean income for each person (across all months) is calculated using `np.nanmean()` to handle missing values.  
   - The results are visualized in a **bar chart**.  
   📈 *Chart 1: Average Income per Person*

3. **Analyze Monthly Income Trend**  
   - The mean income across all individuals is computed for each month.  
   - A **line chart** shows how average income changes over time.  
   📉 *Chart 2: Monthly Income Trend*

---

## ⚙️ Outputs

- **Bar Chart:** Displays the average income per individual.  
- **Line Chart:** Shows the monthly trend of average income across all people.

---

## 💡 Notes

- Missing values (`NaN`) are ignored using `np.nanmean`.  
- All charts include proper labels, titles, and grids for readability.  
- `figsize` parameters are used to ensure clear and proportionate visualization sizes.
