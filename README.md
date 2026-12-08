# Portuguese Bank Term Deposit Prediction (PRCP-1000)

Predicts which bank customers are likely to subscribe to a term deposit after a direct phone-marketing call, and gives the marketing team practical suggestions for improving the campaign.

**Live app:** https://bank-term-deposit-predict.streamlit.app/

---

## 1. Problem statement

A Portuguese bank ran direct phone-call marketing campaigns (May 2008 to November 2010) to promote term deposits. The project covers three tasks:

1. Prepare a complete data analysis report on the data.
2. Build a predictive model that tells the marketing team which customers will buy the product.
3. Give suggestions to the marketing team so more customers buy the product.

It also includes a model comparison report and a report on the challenges faced.

## 2. Dataset

- File used: `bank-additional-full.csv` (UCI Bank Marketing data)
- 41,188 phone calls, 20 input features and one target (`y`: subscribed yes/no)
- Features cover customer details (age, job, marital status, education, loans), call details (contact type, month, day, number of contacts), previous campaign history and economic indicators (employment variation rate, consumer price index, consumer confidence, Euribor 3-month rate, number of employees)
- Only about 11% of customers subscribe, so the data is imbalanced

The dataset is not included in this repository. Download it from the project link given in the problem statement.

## 3. Approach

| Stage | What was done |
|---|---|
| Data cleaning | Removed 12 duplicate rows, checked "unknown" values, treated `pdays = 999` as "never contacted" and added a `previously_contacted` flag |
| Splitting | Stratified 80/20 train/test split done **before** any analysis, so the test set stays untouched |
| Analysis (Task 1) | Distributions, outliers, subscription rate for every categorical feature, chi-square tests, correlation heatmap, mutual information |
| Leakage control | `duration` (call length) was **excluded**, because it is only known after the call ends |
| Preprocessing | Imputation, log transform, scaling and one-hot encoding all run inside a scikit-learn `Pipeline`, so nothing leaks from validation data |
| Models (Task 2) | Baseline, Logistic Regression, Decision Tree, KNN, Random Forest, Histogram Gradient Boosting, XGBoost |
| Selection | Repeated stratified 5-fold cross-validation with **PR-AUC** as the main metric (better than accuracy on imbalanced data), then tuning of the top 3 models |
| Final model | Random Forest, probability-calibrated (isotonic), with a decision threshold of 0.24 chosen on out-of-fold predictions |

## 4. Results (held-out test set, used once)

| Metric | Value |
|---|---|
| ROC-AUC | 0.817 |
| PR-AUC | 0.495 (a random model scores about 0.11) |
| Recall | 0.61 |
| Precision | 0.47 |
| F1 | 0.53 |

- The top 10% of customers ranked by the model contain **47% of all subscribers** (about 4.7 times better than calling at random).
- Cross-validation and test scores are close, so the result is a believable estimate.
- Bootstrap 95% confidence intervals are reported in the notebook.

### Robustness checks
- **Leakage demonstration:** adding `duration` raises ROC-AUC from 0.817 to 0.951, which is why it must stay out of a realistic model.
- **Time-ordered check:** training on earlier calls and testing on later calls gives ROC-AUC of about 0.72. Random-split scores are therefore somewhat optimistic for future campaigns, and the model should be monitored and re-trained on new data in production.

## 5. Key findings and marketing suggestions (Task 3)

These are associations in historical data, not guaranteed effects.

1. **Rank customers instead of calling everyone.** Score each customer with the model and call the highest
