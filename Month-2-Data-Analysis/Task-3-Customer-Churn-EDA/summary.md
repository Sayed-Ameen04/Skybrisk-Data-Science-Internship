# Customer Churn Analysis – Key Findings

## Dataset overview
- Records analysed: **7,043 customers**
- Original columns: **21**
- Churned customers: **1,869**
- Customers retained: **5,174**
- Overall churn rate: **26.54%**
- The blank `TotalCharges` values for zero-tenure customers were converted to 0 after checking the tenure field.

## Top insights
1. **Month-to-month contracts have the highest churn.** Their churn rate is **42.71%**, compared with **11.27%** for one-year contracts and **2.83%** for two-year contracts.
2. **Churn is highest among customers with shorter tenure.** The 0–12 month group has a churn rate of **47.44%**. The rate decreases across the longer-tenure groups.
3. **Electronic check users show the highest churn by payment method.** Their churn rate is **45.29%**.
4. **Customers who churn have higher average monthly charges.** Average monthly charges are **$74.44** for churned customers and **$61.27** for customers who stayed.
5. **The overall churn rate is about one quarter of the dataset.** 1,869 of 7,043 customers are marked as churned.

## Files produced
- `cleaned_customer_churn.csv`
- `encoded_customer_churn.csv`
- Charts saved in `plots/` after running the notebook.

*These are descriptive findings from the supplied dataset; they do not establish causation.*
