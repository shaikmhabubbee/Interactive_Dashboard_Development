import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Interactive Sales Dashboard", page_icon="📊", layout="wide")
st.title("📊 Interactive Sales Dashboard")
st.caption("India store sales | Interactive KPIs, trends and regional comparisons")

@st.cache_data
def load_data():
    df = pd.read_csv("store_sales_india.csv", parse_dates=["Order_Date"])
    df["Month"] = df["Order_Date"].dt.to_period("M").dt.to_timestamp()
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")
min_date, max_date = df["Order_Date"].min().date(), df["Order_Date"].max().date()
date_range = st.sidebar.date_input("Order date range", value=(min_date, max_date),
                                   min_value=min_date, max_value=max_date)
regions = sorted(df["State"].dropna().unique().tolist())
selected_regions = st.sidebar.multiselect("Select state / region", regions, default=regions)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = df[
    df["Order_Date"].dt.date.between(start_date, end_date)
    & df["State"].isin(selected_regions)
].copy()

if filtered.empty:
    st.warning("No records match these filters. Select a wider date range or more states.")
    st.stop()

# KPIs
sales = filtered["Sales"].sum()
profit = filtered["Profit"].sum()
orders = filtered["Order_ID"].nunique()
customers = filtered["Customer_ID"].nunique()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Sales", f"₹{sales:,.0f}")
k2.metric("Total Profit", f"₹{profit:,.0f}")
k3.metric("Total Orders", f"{orders:,}")
k4.metric("Unique Customers", f"{customers:,}")

st.divider()

# Monthly sales trend
st.subheader("1. Monthly sales trend")
monthly = filtered.groupby("Month", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
trend = px.line(monthly, x="Month", y=["Sales", "Profit"], markers=True,
                labels={"value": "Amount (₹)", "Month": "Month", "variable": "Metric"},
                title="Sales and profit movement over time")
trend.update_layout(legend_title_text="Metric")
st.plotly_chart(trend, use_container_width=True)

left, right = st.columns(2)

with left:
    st.subheader("2. Sales by state")
    state_sales = filtered.groupby("State", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    fig_state = px.bar(state_sales, x="State", y="Sales", color="Sales",
                       color_continuous_scale="Blues", title="Which states contribute most sales?",
                       labels={"Sales": "Sales (₹)", "State": "State"})
    fig_state.update_layout(xaxis_tickangle=-35, coloraxis_showscale=False)
    st.plotly_chart(fig_state, use_container_width=True)

with right:
    st.subheader("3. Profit by state")
    state_profit = filtered.groupby("State", as_index=False)["Profit"].sum().sort_values("Profit", ascending=False)
    fig_profit = px.bar(state_profit, x="State", y="Profit", color="Profit",
                        color_continuous_scale="Greens", title="Which states generate most profit?",
                        labels={"Profit": "Profit (₹)", "State": "State"})
    fig_profit.update_layout(xaxis_tickangle=-35, coloraxis_showscale=False)
    st.plotly_chart(fig_profit, use_container_width=True)

# City comparison
st.subheader("4. Top 10 cities by sales")
city_sales = (filtered.groupby("City", as_index=False)
              .agg(Sales=("Sales", "sum"), Orders=("Order_ID", "nunique"))
              .sort_values("Sales", ascending=False).head(10))
fig_city = px.bar(city_sales, x="Sales", y="City", orientation="h", text_auto=".2s",
                  title="Top 10 cities ranked by total sales",
                  labels={"Sales": "Sales (₹)", "City": "City"})
fig_city.update_layout(yaxis={"categoryorder": "total ascending"})
st.plotly_chart(fig_city, use_container_width=True)

st.subheader("Filtered data")
st.dataframe(filtered.sort_values("Order_Date", ascending=False), use_container_width=True, hide_index=True)

st.download_button("Download filtered data (CSV)", filtered.to_csv(index=False).encode("utf-8"),
                   "filtered_store_sales.csv", "text/csv")

st.info("Dataset note: this project uses the synthetic practice dataset supplied with the earlier Geospatial Data Analysis project. Replace it with verified real sales data before making business decisions.")
