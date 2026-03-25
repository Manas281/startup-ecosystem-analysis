import streamlit as st
import pandas as pd

# Page Setup

st.set_page_config(page_title="Startup Dashboard", layout="wide")


# Load Data

df = pd.read_csv("final_startup_dataset.csv")

df["funded_at"] = pd.to_datetime(df["funded_at"])
df["year"] = df["funded_at"].dt.year


# Title

st.title("Startup Ecosystem Dashboard")
st.markdown("Simple analysis of startup funding trends")


# Sidebar Filters

st.sidebar.header("Filters")

year_filter = st.sidebar.selectbox(
    "Select Year",
    ["All"] + sorted(df["year"].dropna().unique().tolist())
)

industry_filter = st.sidebar.selectbox(
    "Select Industry",
    ["All"] + sorted(df["industry"].dropna().unique().tolist())
)

# Apply filters
filtered_df = df.copy()

if year_filter != "All":
    filtered_df = filtered_df[filtered_df["year"] == year_filter]

if industry_filter != "All":
    filtered_df = filtered_df[filtered_df["industry"] == industry_filter]


# KPIs Top Metrics

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Funding", f"${filtered_df['amount_raised'].sum():,.0f}")
col2.metric("Total Deals", len(filtered_df))
col3.metric("Companies", filtered_df["company_name"].nunique())
col4.metric("Avg Deal Size", f"${filtered_df['amount_raised'].mean():,.0f}")

st.divider()


# Charts Row 1

col1, col2 = st.columns(2)

# Funding Trend
with col1:
    st.subheader("Funding Trend")
    trend = filtered_df.groupby("year")["amount_raised"].sum()
    st.line_chart(trend)

# Top Industries
with col2:
    st.subheader("Top Industries")
    industries = filtered_df["industry"].value_counts().head(10)
    st.bar_chart(industries)


# Charts Row 2

col3, col4 = st.columns(2)

# Top Companies
with col3:
    st.subheader("Top Companies")
    top_companies = (
        filtered_df.groupby("company_name")["amount_raised"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    st.bar_chart(top_companies)

# Locations
with col4:
    st.subheader("Top Locations")
    locations = filtered_df["country_code"].value_counts().head(10)
    st.bar_chart(locations)


# Charts Row 3

col5, col6 = st.columns(2)

# Funding Stages
with col5:
    st.subheader("Funding Stages")
    stages = filtered_df["funding_round_type"].value_counts()
    st.bar_chart(stages)

# Avg Deal Trend
with col6:
    st.subheader("Avg Deal Size Trend")
    avg_deal = filtered_df.groupby("year")["amount_raised"].mean()
    st.line_chart(avg_deal)


# Insights Section
    
st.divider()
st.subheader("Key Insights")

st.write("""
- Funding has generally increased over the years.
- A small number of companies receive the majority of funding.
- Technology-related industries dominate investments.
- Certain countries act as major startup hubs.
- Early-stage funding rounds are most frequent.
""")


# Data Preview

st.divider()
st.subheader("Data Preview")
st.dataframe(filtered_df.head(100))