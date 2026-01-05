import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(page_title="Interactive Dashboard", layout="wide")

st.title("📊 Interactive Data Visualization Dashboard")
st.markdown("This dashboard allows users to explore the dataset interactively using filters and dynamic charts.")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("interactive_dashboard/data/cleaned_data.csv")

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")

numeric_cols = df.select_dtypes(include="number").columns.tolist()
numeric_cols = [col for col in numeric_cols if df[col].min() != df[col].max()]
selected_col = st.sidebar.selectbox("Select Numeric Column", numeric_cols)

# Range filter
min_val, max_val = float(df[selected_col].min()), float(df[selected_col].max())
value_range = st.sidebar.slider("Select Range", min_val, max_val, (min_val, max_val))

filtered_df = df[(df[selected_col] >= value_range[0]) & (df[selected_col] <= value_range[1])]

# KPIs
st.subheader("Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Rows", filtered_df.shape[0])
col2.metric("Mean", round(filtered_df[selected_col].mean(), 2))
col3.metric("Std Dev", round(filtered_df[selected_col].std(), 2))

# Charts
st.subheader("Visualizations")

c1, c2 = st.columns(2)

with c1:
    fig1 = px.histogram(filtered_df, x=selected_col, nbins=30, title="Histogram")
    st.plotly_chart(fig1, width='stretch')

with c2:
    fig2 = px.box(filtered_df, y=selected_col, title="Box Plot")
    st.plotly_chart(fig2, use_container_width=True)

# Correlation heatmap
st.subheader("Correlation Heatmap")
corr = filtered_df[numeric_cols].corr()
fig3 = px.imshow(corr, text_auto=True, title="Correlation Matrix")
st.plotly_chart(fig3, width='stretch')

# Data preview
st.subheader("Data Preview")
st.dataframe(filtered_df)

st.markdown("---")
st.markdown("✅ **How to run:**  \
`pip install streamlit pandas plotly`  \
`streamlit run dashboARD.py`")
