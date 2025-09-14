
"""Titanic-like exploratory analysis script (synthetic copy).

This project uses a synthetic Titanic-like dataset (titanic.csv) generated to mirror
the structure commonly found on Kaggle. If you prefer the original Kaggle dataset,
download it and replace 'titanic.csv' with the real file.

Files created in this folder:
 - titanic.csv
 - plot1_survival_by_sex.png
 - plot2_age_kde.png
 - plot3_age_by_class_boxplot.png
 - plot4_fare_by_class_violin.png
 - plot5_survival_counts_by_class.png

Run this script with: python analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("titanic.csv")

# 1) Survival rate by sex
sr = df.groupby("sex")["survived"].mean().reindex(["male","female"])
plt.figure(figsize=(6,4))
plt.bar(sr.index, sr.values)
plt.ylim(0,1)
plt.title("Survival Rate by Sex")
plt.ylabel("Survival Rate (proportion)")
plt.savefig("plot1_survival_by_sex.png", bbox_inches='tight')
plt.close()

# 2) Age KDE (using pandas/matplotlib)
plt.figure(figsize=(6,4))
df['age'].dropna().plot.kde()
plt.title("Age Distribution (KDE)")
plt.xlabel("Age")
plt.savefig("plot2_age_kde.png", bbox_inches='tight')
plt.close()

# 3) Boxplot: Age by class
plt.figure(figsize=(6,4))
classes = [1,2,3]
data_by_class = [df.loc[df['pclass']==c,'age'].dropna() for c in classes]
plt.boxplot(data_by_class, labels=['1st','2nd','3rd'])
plt.title("Age Distribution by Passenger Class (Boxplot)")
plt.ylabel("Age")
plt.savefig("plot3_age_by_class_boxplot.png", bbox_inches='tight')
plt.close()

# 4) Violin: Fare by class
plt.figure(figsize=(6,4))
fares_by_class = [df.loc[df['pclass']==c,'fare'].dropna() for c in classes]
plt.violinplot(fares_by_class, showmeans=False, showmedians=True)
plt.xticks([1,2,3], ['1st','2nd','3rd'])
plt.title("Fare Distribution by Passenger Class (Violin)")
plt.ylabel("Fare")
plt.savefig("plot4_fare_by_class_violin.png", bbox_inches='tight')
plt.close()

# 5) Stacked bar: survival counts by class
plt.figure(figsize=(6,4))
ct = df.groupby(['pclass','survived']).size().unstack(fill_value=0)
plt.bar(['1st','2nd','3rd'], ct.loc[[1,2,3],0], label='Died')
plt.bar(['1st','2nd','3rd'], ct.loc[[1,2,3],1], bottom=ct.loc[[1,2,3],0], label='Survived')
plt.title('Survival counts by Passenger Class')
plt.ylabel('Count')
plt.legend()
plt.savefig("plot5_survival_counts_by_class.png", bbox_inches='tight')
plt.close()

# --- OPTIONAL Seaborn examples (commented out) ---
# import seaborn as sns
# sns.barplot(data=df, x='sex', y='survived')
# sns.kdeplot(data=df['age'].dropna())
# sns.boxplot(data=df, x='pclass', y='age')
# sns.violinplot(data=df, x='pclass', y='fare')
