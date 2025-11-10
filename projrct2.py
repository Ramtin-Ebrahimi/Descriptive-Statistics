import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# ---------------------------------------------------------------
df = pd.read_csv('exercise_2/data/data.csv')

# ---------------------------------------------------------------
namelist = []
meanlist = []
income_columns = [col for col in df.columns if "income" in col.lower()]
rows, cols = df.shape
for i in range(rows):
    list_mean = []
    namelist.append(df.iloc[i]['Name'])
    meanlist.append(np.nanmean(df.iloc[i][income_columns].values))

plt.figure(figsize=(5,5))
plt.bar(namelist, meanlist)
plt.title('Chart Showing Average Income Per Person')
plt.xlabel('Person')
plt.grid(True)
plt.ylabel('Income')
plt.show()

# --------------------------------------------------------------- 
income_columns = [col for col in df.columns if "income" in col.lower()]
monthly_income = np.mean(df[income_columns].values, axis=0)
months = [col.replace(" income", "") for col in income_columns]

plt.figure(figsize=(12,5))
plt.plot(months, monthly_income, marker='o')
plt.title('Monthly Income Trend Chart')
plt.xlabel("Munth")
plt.ylabel('Average Income')
plt.grid(True)
plt.show()
