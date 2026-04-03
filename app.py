import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Telangana PDS Analytics",
    layout="wide",
)

df = pd.read_csv("final_data.csv")

st.title("📊 Telangana PDS Analytics Dashboard")
st.markdown("Analyze Fair Price Shop performance using clustering insights")

# Sidebar filters
st.sidebar.header("🔍 Filters")

district = st.sidebar.selectbox(
    "Select District",
    sorted(df['distName'].dropna().unique())
)

cluster_filter = st.sidebar.multiselect(
    "Select Cluster",
    sorted(df['cluster'].unique()),
    default=sorted(df['cluster'].unique())
)

filtered = df[
    (df['distName'] == district) &
    (df['cluster'].isin(cluster_filter))
]

# KPI Metrics
st.subheader("📌 Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Shops", len(filtered))
col2.metric("Avg Utilization", round(filtered['utilization_ratio'].mean(), 2))
col3.metric("Total Quantity", int(filtered['total_quantity'].sum()))
col4.metric("Avg Transactions", int(filtered['noOfTrans'].mean()))

st.subheader("📊 Cluster Distribution")

cluster_counts = filtered['cluster'].value_counts().sort_index()

st.bar_chart(cluster_counts)

st.subheader("Shop Data")
st.dataframe(filtered)

st.subheader("Shop Locations")

map_data = filtered[['latitude', 'longitude']].dropna()
st.map(map_data)


shop_id = st.selectbox("Select Shop", df['shopNo'].astype(str))

shop_data = df[df['shopNo'].astype(str) == shop_id]
st.write(shop_data)

st.subheader("Cluster Insights")

st.write("""
- Cluster 0: Moderate performing shops  
- Cluster 1: Low activity rural shops  
- Cluster 2: High demand shops  
- Cluster 3: High volume / anomaly candidates  
""")