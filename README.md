# Portuguese Bank Term Deposit Prediction 

Predicts which bank customers are likely to subscribe to a term deposit after a direct phone-marketing call, and gives the marketing team practical suggestions for improving the campaign.

**Live app:** https://bank-term-deposit-predict.streamlit.app/

---

## 🎯 Problem Statement

Banks use phone marketing campaigns to promote term deposits.
However, contacting every customer is time-consuming and costly.

The objective of this project is to:
- Analyze customer and campaign data.
- Identify factors influencing customer subscriptions.
- Build a machine learning classification model.
- Help banks identify customers who are more likely to subscribe.

## 📊 Dataset Description

- File used: `bank-additional-full.csv` (UCI Bank Marketing data)
- 41,188 phone calls, 20 input features and one target (`y`: subscribed yes/no)
- Features cover customer details (age, job, marital status, education, loans), call details (contact type, month, day, number of contacts), previous campaign history and economic indicators (employment variation rate, consumer price index, consumer confidence, Euribor 3-month rate, number of employees)
- Only about 11% of customers subscribe, so the data is imbalanced
- Dataset: Portuguese Bank Marketing Dataset
- Records analyzed: 41,000+
- Problem Type: Binary Classification
- Target Variable: Subscription to a term deposit (Yes/No)

The dataset contains customer, contact, campaign and previous marketing information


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

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| SciPy | Statistical analysis |
| Scikit-learn | Machine Learning |
| XGBoost | Model development |
| Streamlit | Web application |
| Matplotlib / Seaborn | Data visualization |

## 🧹 Data Cleaning and Preprocessing

The following preprocessing activities were performed:

- Checked and handled duplicate records.
- Identified unknown values.
- Examined and handled outliers.
- Prepared customer and campaign features.
- Prepared data for machine learning.

## 📈 Exploratory Data Analysis (EDA)

Analyzed customer and campaign characteristics to understand subscription patterns.

Key findings:

- Overall subscription conversion rate: 11%.
- Mobile contact conversion: 14.7%.
- Landline contact conversion: 5.4%.
- Previous campaign success: 66%.
- New contacts: 8.8%.

Statistical analysis using Chi-square tests helped identify important conversion drivers.

## 🤖 Model Building

A Random Forest classification model was developed to predict customer term deposit subscriptions.

Model development included:

- Feature preparation.
- Training and testing.
- Model evaluation.
- Excluding call duration to prevent data leakage.

## 📊 Model Evaluation

| Metric | Result |
|---|---:|
| Model | Random Forest |
| ROC-AUC | 0.82 |
| Top 10% customer capture | 47% |
| Lift | 4.7x |

The model helped identify a smaller group of customers with a higher likelihood of subscribing.

## ✅ Results and Conclusion

The project demonstrated how machine learning can support bank marketing campaigns.

Key outcomes:

- Analyzed 41,000+ marketing records.
- Identified customer conversion patterns.
- Achieved 0.82 ROC-AUC.
- Captured 47% of subscribers within the top 10% customer segment.

This approach can help banks prioritize potential customers and improve campaign efficiency.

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

## 💻 How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/gbhanu18/portuguese-bank-term-deposit-prediction.git
```

### 2. Navigate to the project folder

```bash
cd portuguese-bank-term-deposit-prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

### 5. Open the application

The application will open in your browser. If it does not open automatically, visit:

```text
http://localhost:8501
```
## 🖥️ Application Preview

![Application Screenshot1](images/app-screenshot1.png)
![Application Screenshot2](images/app-screenshot2.png)

## 📈 EDA Results

![EDA Screenshot](images/eda-screenshot.png)

## 🤖 Model Evaluation

![Model Evaluation](images/model-evaluation.png)

## 🔗 Project Links

- Live Application: https://bank-term-deposit-predict.streamlit.app/
- GitHub Repository: https://github.com/gbhanu18/portuguese-bank-term-deposit-prediction

---

