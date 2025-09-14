# Titanic Exploratory Visualizations (Synthetic copy)

**Dataset chosen:** Titanic - Machine Learning from Disaster (commonly available on Kaggle).

**Note:** This package contains a *synthetic* Titanic-like dataset (`titanic.csv`) generated locally because the execution environment cannot download external files. The synthetic dataset mirrors the common structure of the Kaggle Titanic dataset: `survived`, `pclass`, `sex`, `age`, `fare`.

If you want the original Kaggle dataset, download it from Kaggle and replace `titanic.csv` with the real CSV.

## What I produced
- `analysis.py` — Python script to recreate plots.
- `titanic.csv` — synthetic dataset CSV (structure matches the Kaggle version).
- `plot1_survival_by_sex.png`
- `plot2_age_kde.png`
- `plot3_age_by_class_boxplot.png`
- `plot4_fare_by_class_violin.png`
- `plot5_survival_counts_by_class.png`

## Short description of the dataset
The Titanic dataset contains passenger information (age, sex, passenger class, fare, and whether they survived). It's commonly used for EDA and classification tasks.

## Visualizations (screenshots)
The plot image files are included in this folder:
- `plot1_survival_by_sex.png`
- `plot2_age_kde.png`
- `plot3_age_by_class_boxplot.png`
- `plot4_fare_by_class_violin.png`
- `plot5_survival_counts_by_class.png`

## Insights / Observations (from the visualizations)
1. **Survival differs strongly by sex** — Females have notably higher survival rates than males in this dataset.
2. **Age distribution** — The dataset shows a spread of ages with many young adults; some ages are missing, so imputation or careful handling is needed for age-based modeling.
3. **Class-related differences** — Higher passenger classes (1st) have higher median ages and much higher fares, and they also show better survival counts/proportions.
4. **Fare skew** — Fare distributions are heavily right-skewed (long tails), especially in 1st class.
5. **Survival vs Class** — Higher class passengers had better survival counts and proportions, indicating socioeconomic advantage in survival probability.

## How to reproduce locally
1. Clone the repository.
2. (Optional) Create a virtual environment and install dependencies:
   ```bash
   pip install pandas matplotlib seaborn
   ```
3. Run the analysis script:
   ```bash
   python analysis.py
   ```

## To replace the synthetic dataset with Kaggle's original
1. Download the Titanic dataset from Kaggle (competition `titanic` or dataset `titanic`).
2. Place the CSV into this folder and name it `titanic.csv` (or update `analysis.py` to point to the downloaded filename).
3. Run `python analysis.py` to regenerate the plots.

---
