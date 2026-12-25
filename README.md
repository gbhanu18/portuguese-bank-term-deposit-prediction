# 🏦 Portuguese Bank – Term Deposit Prediction

## 📌 Project Overview

This project uses Machine Learning to predict whether a customer will subscribe to a term deposit based on customer information, previous campaign interactions, and economic indicators.

The goal is to help banks identify potential customers and improve telemarketing campaign effectiveness.

## 🎯 Problem Statement

Bank marketing campaigns involve contacting customers to promote term deposits. However, not every customer is interested in subscribing.

This project develops a classification model to predict customer subscription behaviour and support better marketing decisions.

## 📂 Dataset Description

- Dataset: Portuguese Bank Marketing Dataset
- Task: Binary Classification
- Target Variable: `y`
- Target Classes:
  - `yes` – Customer subscribed to a term deposit.
  - `no` – Customer did not subscribe.

The dataset contains customer demographics, campaign details, previous contact information, and economic indicators.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Random Forest
- Streamlit
- Joblib
- Jupyter Notebook

## ⚙️ Project Workflow

1. Data Loading and Understanding
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Handling Class Imbalance
6. Model Training and Comparison
7. Hyperparameter Tuning
8. Model Evaluation
9. Streamlit Application Development
10. Model Deployment

## 📊 Exploratory Data Analysis

EDA was performed to understand customer characteristics, campaign performance, subscription patterns, and relationships between features.

![EDA Results](images/eda-screenshot.png)

## 🤖 Model Development and Evaluation

Several classification approaches were explored, and Random Forest was selected as the final model.

### Test Performance

The following results were obtained using the selected probability threshold of 0.24.

| Metric | Score |
|---|---:|
| ROC-AUC | 0.8169 |
| PR-AUC | 0.4954 |
| Accuracy | 87.82% |
| Precision | 46.88% |
| Recall | 60.78% |
| F1-score | 52.93% |

![Model Evaluation](images/model-evaluation.png)

**Note:** Accuracy alone is not sufficient for this imbalanced classification problem. Precision and recall are also important for evaluating potential customer subscriptions.

## 🖥️ Application Preview

### 1. Application Homepage

![Application Homepage](images/app-screenshot.png1.png)

### 2. Customer Prediction Result

![Customer Prediction Result](images/app-screenshot.png2.png)

## 🚀 Live Demo

Try the deployed application:

**[Open Bank Term Deposit Prediction App](https://bank-term-deposit-predict.streamlit.app/)**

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

Visit:

```text
http://localhost:8501
```

## 📁 Project Structure

```text
portuguese-bank-term-deposit-prediction/
│
├── images/
│   ├── app-screenshot.png1.png
│   ├── app-screenshot.png2.png
│   ├── eda-screenshot.png
│   └── model-evaluation.png
│
├── PRCP-1000-ProtugeseBank.ipynb
├── app.py
├── bank_term_deposit_model.joblib
├── requirements.txt
└── README.md
```

## 🔗 Project Links

- **GitHub Repository:** https://github.com/gbhanu18/portuguese-bank-term-deposit-prediction
- **Live Streamlit Application:** https://bank-term-deposit-predict.streamlit.app/
- **GitHub Profile:** https://github.com/gbhanu18

## 👨‍💻 Author

**Bhanu Prakash**

B.Tech – Computer Science and Engineering (Artificial Intelligence and Machine Learning), 2026.

Interested in Data Science, Data Analytics, Machine Learning, and building real-world applications.

- GitHub: https://github.com/gbhanu18
- LinkedIn: https://linkedin.com/in/gbhanu18

---

⭐ If you find this project useful, feel free to star the repository!
