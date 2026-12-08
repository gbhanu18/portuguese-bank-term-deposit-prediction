import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Term Deposit Predictor", page_icon="🏦")


@st.cache_resource
def load_model(path="bank_term_deposit_model.joblib"):
    return joblib.load(path)


def add_features(d):
    d = d.copy()
    d["previously_contacted"] = (d["pdays"] != 999).astype(int)
    d["pdays"] = d["pdays"].replace(999, np.nan)
    return d


art = load_model()

st.title("🏦 Term Deposit Subscription Predictor")
st.caption("Portuguese bank marketing campaign (PRCP-1000). Enter customer details to estimate "
           "the chance that the customer subscribes to a term deposit.")

c1, c2 = st.columns(2)
with c1:
    age = st.number_input("Age", 17, 100, 35)
    job = st.selectbox("Job", ["admin.", "blue-collar", "entrepreneur", "housemaid", "management", "retired",
                               "self-employed", "services", "student", "technician", "unemployed", "unknown"])
    marital = st.selectbox("Marital status", ["married", "single", "divorced", "unknown"])
    education = st.selectbox("Education", ["university.degree", "high.school", "professional.course", "basic.9y",
                                           "basic.6y", "basic.4y", "illiterate", "unknown"])
    default = st.selectbox("Credit in default?", ["no", "yes", "unknown"])
    housing = st.selectbox("Housing loan?", ["yes", "no", "unknown"])
    loan = st.selectbox("Personal loan?", ["no", "yes", "unknown"])
    contact = st.selectbox("Contact type", ["cellular", "telephone"])
    month = st.selectbox("Last contact month", ["mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], index=2)
    day_of_week = st.selectbox("Last contact day", ["mon", "tue", "wed", "thu", "fri"])
with c2:
    campaign = st.number_input("Contacts in this campaign", 1, 60, 2)
    pdays = st.number_input("Days since previous campaign contact (999 = never contacted)", 0, 999, 999)
    previous = st.number_input("Contacts before this campaign", 0, 10, 0)
    poutcome = st.selectbox("Previous campaign outcome", ["nonexistent", "failure", "success"])
    emp_var = st.number_input("Employment variation rate", -4.0, 2.0, -1.8, step=0.1)
    cpi = st.number_input("Consumer price index", 90.0, 95.0, 92.893, step=0.001, format="%.3f")
    cci = st.number_input("Consumer confidence index", -55.0, -25.0, -46.2, step=0.1)
    euribor = st.number_input("Euribor 3-month rate", 0.0, 6.0, 1.299, step=0.001, format="%.3f")
    nr_emp = st.number_input("Number of employees (thousands)", 4900.0, 5300.0, 5099.1, step=0.1)

if st.button("Predict", type="primary"):
    record = {"age": age, "job": job, "marital": marital, "education": education, "default": default,
              "housing": housing, "loan": loan, "contact": contact, "month": month, "day_of_week": day_of_week,
              "campaign": campaign, "pdays": pdays, "previous": previous, "poutcome": poutcome,
              "emp.var.rate": emp_var, "cons.price.idx": cpi, "cons.conf.idx": cci,
              "euribor3m": euribor, "nr.employed": nr_emp}
    row = add_features(pd.DataFrame([record]))
    prob = float(art["pipeline"].predict_proba(row[art["features"]])[:, 1][0])
    st.metric("Probability of subscribing", f"{prob:.1%}")
    if prob >= art["threshold"]:
        st.success("Recommended: contact this customer.")
    else:
        st.warning("Lower priority: probability is below the campaign threshold.")
    st.caption(f"Model: {art['model_name']} | decision threshold: {art['threshold']:.2f}")