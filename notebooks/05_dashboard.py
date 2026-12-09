"""
Credit-Analysis-System - Interactive Dashboard (Streamlit)
Run with: streamlit run notebooks/05_dashboard.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Credit Analysis Dashboard", layout="wide")
st.title("📊 Credit Analysis System - Dashboard")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/processed/clean_credit_data.csv")
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
min_score = st.sidebar.slider("Minimum Credit Score", 300, 850, 500)
min_income = st.sidebar.slider("Minimum Income (BRL)", 1200, 25000, 3000)

filtered = df[(df['credit_score'] >= min_score) & (df['income'] >= min_income)]

st.write(f"**Filtered customers:** {len(filtered):,} / {len(df):,}")

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Default Rate", f"{filtered['default'].mean():.2%}")
col2.metric("Avg Credit Score", f"{filtered['credit_score'].mean():.0f}")
col3.metric("Avg Income", f"R$ {filtered['income'].mean():,.0f}")

# Charts
st.subheader("Default Rate by Income Bracket")
fig, ax = plt.subplots()
filtered.groupby('income_bracket')['default'].mean().sort_values().plot(kind='barh', ax=ax)
st.pyplot(fig)

st.subheader("Default Rate by Credit Score Bracket")
fig2, ax2 = plt.subplots()
filtered.groupby('score_bracket')['default'].mean().sort_values().plot(kind='barh', color='coral', ax=ax2)
st.pyplot(fig2)

st.subheader("Scenario Simulation: Score Cutoff")
cutoff = st.slider("New Score Cutoff", 400, 700, 580)
current = df[df['credit_score'] >= 300]
new = df[df['credit_score'] >= cutoff]

vol_red = round((1 - len(new)/len(current)) * 100, 2)
def_red = round((current['default'].mean() - new['default'].mean()) * 100, 2)

st.write(f"**Volume Reduction:** {vol_red}%")
st.write(f"**Default Reduction:** {def_red}%")

st.success("Dashboard ready for recruiter demo!")
