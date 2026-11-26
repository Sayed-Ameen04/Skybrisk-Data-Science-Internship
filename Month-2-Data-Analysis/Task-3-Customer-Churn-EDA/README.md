# Task 3 – Customer Churn Exploratory Data Analysis

## Objective
Explore the Telco Customer Churn dataset, prepare it for analysis, and identify customer and service patterns associated with churn.

## Dataset
- File: `WA_Fn-UseC_-Telco-Customer-Churn.csv`
- Original size: 7,043 rows and 21 columns
- Target column: `Churn`

## Work completed
1. Checked dataset structure, data types, missing values, and duplicate rows.
2. Converted `TotalCharges` from text to numeric values.
3. Treated blank `TotalCharges` values for customers with zero tenure as 0.
4. Added `TenureGroup`, `AvgMonthlySpend`, and `MonthlySpendGroup`.
5. Encoded binary Yes/No fields and gender, then applied one-hot encoding to remaining categorical columns for numerical analysis.
6. Created visualizations for churn distribution, contract type, monthly charges, tenure, payment method, and feature correlations.

## Main files
- `Customer_Churn_Analysis.ipynb` – complete analysis notebook.
- `cleaned_customer_churn.csv` – cleaned dataset with engineered features.
- `encoded_customer_churn.csv` – encoded dataset for numerical analysis.
- `summary.md` – key findings from the dataset.
- `plots/` – visualizations generated when the notebook is run.

## How to run
1. Keep the notebook and source CSV in this folder.
2. Install the packages listed in the parent `requirements.txt`.
3. Open `Customer_Churn_Analysis.ipynb` in Jupyter Notebook or VS Code.
4. Run all cells from top to bottom. The notebook creates the `plots` folder and saves the charts and cleaned CSV outputs.

## Note
The findings describe patterns in this dataset. They show association, not proof that a particular factor causes a customer to leave.
