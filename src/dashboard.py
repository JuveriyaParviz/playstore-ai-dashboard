import streamlit as st
import pandas as pd
import numpy as np

@st.cache_data
def load_data():
    return pd.read_csv("data/cleaned_playstore_data.csv")

apps_df = load_data()

# =========================
# TITLE
# =========================
st.title("📱 Google Play Store App Intelligence Dashboard")
st.markdown("AI-powered insights using ratings, sentiment, and installs.")

# =========================
# SIDEBAR FILTERS
# =========================
st.sidebar.header("Filters")

# Category filter
category = st.sidebar.selectbox(
    "Select App Category",
    ["All"] + sorted(apps_df['Category'].unique())
)

# App type filter
app_type = st.sidebar.selectbox(
    "Select App Type",
    ["All", "Free", "Paid"]
)

# Minimum rating filter
min_rating = st.sidebar.slider(
    "Minimum Rating",
    min_value=0.0,
    max_value=5.0,
    value=3.5,
    step=0.1
)

# Minimum installs filter
min_installs = st.sidebar.selectbox(
    "Minimum Installs",
    [0, 1000, 10000, 100000, 1000000],
    index=2
)

# =========================
# APPLY FILTERS
# =========================
filtered_df = apps_df.copy()

if category != "All":
    filtered_df = filtered_df[filtered_df['Category'] == category]

if app_type != "All":
    filtered_df = filtered_df[filtered_df['Type'] == app_type]

filtered_df = filtered_df[
    (filtered_df['Rating'] >= min_rating) &
    (filtered_df['Installs'] >= min_installs)
]

# =========================
# KPI METRICS
# =========================
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Apps", len(filtered_df))

with col2:
    st.metric("Average Rating", round(filtered_df['Rating'].mean(), 2))

with col3:
    free_percentage = (filtered_df['Type'] == 'Free').mean() * 100
    st.metric("Free Apps (%)", f"{free_percentage:.1f}%")

with col4:
    st.metric("Avg Sentiment", round(filtered_df['Sentiment'].mean(), 3))

# =========================
# SUMMARY
# =========================
st.markdown("""
### 📊 Dashboard Summary

- **Good App Score** combines rating (quality), sentiment (user satisfaction), and installs (adoption).
- **Suspicious apps** have high ratings but negative sentiment, indicating potential user dissatisfaction.
- **Hidden gems** show strong positive sentiment despite lower ratings, suggesting underrated apps.
- Use the sidebar filters to explore apps by category, pricing model, quality, and popularity.
""")

# =========================
# TOP APPS
# =========================
st.subheader("🏆 Top Apps by Good App Score")

top_apps = filtered_df.sort_values(
    by='Good_App_Score',
    ascending=False
).head(10)

st.dataframe(
    top_apps[['App', 'Category', 'Rating', 'Sentiment', 'Installs', 'Good_App_Score']]
)

# =========================
# RATING VS SENTIMENT
# =========================
st.subheader("📊 Rating vs Sentiment")

st.scatter_chart(
    filtered_df[['Rating', 'Sentiment']]
)

# =========================
# SUSPICIOUS APPS
# =========================
st.subheader("🚩 Suspicious Apps (High Rating, Negative Sentiment)")

st.dataframe(
    filtered_df[
        (filtered_df['Rating'] >= 4.0) &
        (filtered_df['Sentiment'] < 0)
    ][['App', 'Rating', 'Sentiment']].head(10)
)

# =========================
# HIDDEN GEMS
# =========================
st.subheader("💎 Hidden Gems (Lower Rating, Positive Sentiment)")

st.dataframe(
    filtered_df[
        (filtered_df['Rating'] < 4.0) &
        (filtered_df['Sentiment'] > 0.2)
    ][['App', 'Rating', 'Sentiment']].head(10)
)
