import streamlit as st
import pandas as pd
from pathlib import Path
import plotly.express as px

st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🦉",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: radial-gradient(
        ellipse at top right,
        #354361 0%,
        #172237 30%,
        #080C15 75%
    );
    background-attachment: fixed;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #354967 0%,
        #1B2942 100%
    );
    border-right: 1px solid #465A78;
}

[data-testid="stMetric"] {
    background-color: #172237;
    border: 1px solid #2D3B55;
    border-radius: 16px;
    padding: 20px;
}

[data-testid="stMetricLabel"] {
    color: #A5B4FC;
}

[data-testid="stMetricValue"] {
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)

logo_col, title_col = st.columns([1, 8])

with logo_col:
    st.image(
        str(Path(__file__).parent / "owl.svg"),
        width=85
    )

with title_col:
    st.title("Zippto Night Owl")
    st.markdown("**DEMAND · ECONOMICS · EXPERIMENTS**")
    st.caption("Executive Analytics | 8-week post-launch review")

st.divider()

@st.cache_data
def load_data():
    path = Path(__file__).parent / "dashboard_data.csv"
    return pd.read_csv(path)

df = load_data()

st.sidebar.header("Dashboard Filters")

cities = st.sidebar.multiselect(
    "City",
    options=sorted(df["city"].unique()),
    default=sorted(df["city"].unique())
)

hour_bands = st.sidebar.multiselect(
    "Hour Band",
    options=["day", "night"],
    default=["day", "night"]
)

weeks = st.sidebar.multiselect(
    "Week",
    options=list(range(1, 9)),
    default=list(range(1, 9))
)

groups = st.sidebar.multiselect(
    "Experiment Group",
    options=sorted(df["experiment_group"].unique()),
    default=sorted(df["experiment_group"].unique())
)

filtered_df = df[
    df["city"].isin(cities) &
    df["hour_band"].isin(hour_bands) &
    df["week"].isin(weeks) &
    df["experiment_group"].isin(groups)
]



if filtered_df.empty:
    st.warning("No orders match the selected filters.")
    st.stop()

total_orders = len(filtered_df)
gmv = filtered_df["gmv"].sum()
aov = filtered_df["gmv"].mean()

margin = filtered_df["contribution_margin"].mean()

customer_orders = filtered_df.groupby("customer_id")["order_id"].count()
repeat_rate = (customer_orders >= 2).mean() * 100

on_time = filtered_df["on_time"].mean() * 100

st.subheader("Key Performance Indicators")

c1, c2, c3 = st.columns(3)
c4, c5, c6 = st.columns(3)

c1.metric("📦 Total Orders", f"{total_orders:,}")
c2.metric("💰 Gross GMV", f"₹{gmv:,.2f}")
c3.metric("🛒 AOV", f"₹{aov:.2f}")

c4.metric("📊 Margin per Order", f"₹{margin:.2f}")
c5.metric("👥 Repeat Rate", f"{repeat_rate:.2f}%")
c6.metric("⏱️ On-time Delivery", f"{on_time:.2f}%")

st.divider()

tab1, tab2, tab3 = st.tabs([
    "📊 Overview",
    "🧪 Experiment Analysis",
    "🏪 Store Insights"
])

with tab1:
    st.subheader("Weekly Order Trend")
    weekly_orders = (
        filtered_df.groupby("week")["order_id"]
        .count()
        .reset_index(name="Total Orders")
    )

    fig = px.area(
        weekly_orders,
        x="week",
        y="Total Orders",
        markers=True,
        color_discrete_sequence=["#818CF8"],
        labels={"week": "Week"}
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172237",
        plot_bgcolor="#172237",
        xaxis=dict(dtick=1),
        hovermode="x unified"
    )   
    st.plotly_chart(fig)
    st.subheader("Contribution Margin by City")

    city_margin = (
        filtered_df.groupby("city")["contribution_margin"]
        .mean()
        .reset_index(name="Margin per Order")
    )

    city_margin["Profitability"] = city_margin[
        "Margin per Order"
    ].apply(lambda x: "Profit" if x >= 0 else "Loss")

    fig = px.bar(
        city_margin,
        x="Margin per Order",
        y="city",
        orientation="h",
        color="Profitability",
        color_discrete_map={
            "Profit": "#5EEAD4",
            "Loss": "#FB7185"
        }
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172237",
        plot_bgcolor="#172237",
        showlegend=False,
        yaxis_title="City"
    )

    st.plotly_chart(fig)
    st.subheader("Day vs Night Profitability")

    band_margin = (
        filtered_df.groupby("hour_band")["contribution_margin"]
        .mean()
        .reset_index(name="Margin per Order")
    )

    band_margin["Profitability"] = band_margin[
        "Margin per Order"
    ].apply(lambda x: "Profit" if x >= 0 else "Loss")

    fig = px.bar(
        band_margin,
        x="hour_band",
        y="Margin per Order",
        color="Profitability",
        color_discrete_map={
            "Profit": "#5EEAD4",
            "Loss": "#FB7185"
        },
        text_auto=".2f",
        labels={"hour_band": "Hour Band"}
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172237",
        plot_bgcolor="#172237",
        showlegend=False
    )

    st.plotly_chart(fig)

with tab2:
    st.subheader("Experiment Group Performance")

    group_summary = filtered_df.groupby("experiment_group").agg(
        total_orders=("order_id", "count"),
        aov=("gmv", "mean"),
        margin_per_order=("contribution_margin", "mean")
    )

    st.dataframe(group_summary.round(2))
    fig = px.bar(
        group_summary.reset_index(),
        x="experiment_group",
        y="margin_per_order",
        color="experiment_group",
        color_discrete_map={
            "control": "#818CF8",
            "free_delivery": "#FBBF24"
        },
        text_auto=".2f",
        labels={
            "experiment_group": "Experiment Group",
            "margin_per_order": "Margin per Order (₹)"
        }
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172237",
        plot_bgcolor="#172237",
        showlegend=False
    )

    st.plotly_chart(fig)

with tab3:
    st.subheader("Store-Level Drilldown")

    selected_city = st.selectbox(
        "Select a city to explore its stores",
        sorted(filtered_df["city"].unique())
    )

    city_data = filtered_df[
        filtered_df["city"] == selected_city
    ]

    store_summary = city_data.groupby("store_id").agg(
        total_orders=("order_id", "count"),
        total_margin=("contribution_margin", "sum"),
        margin_per_order=("contribution_margin", "mean")
    )

    st.dataframe(
        store_summary.sort_values("total_margin").round(2)
    )

    store_chart = store_summary.reset_index()

    store_chart["Profitability"] = store_chart[
        "margin_per_order"
    ].apply(lambda x: "Profit" if x >= 0 else "Loss")

    fig = px.bar(
        store_chart.sort_values("margin_per_order"),
        x="margin_per_order",
        y="store_id",
        orientation="h",
        color="Profitability",
        color_discrete_map={
            "Profit": "#5EEAD4",
            "Loss": "#FB7185"
        },
        text_auto=".2f",
        labels={
            "store_id": "Store",
            "margin_per_order": "Margin per Order (₹)"
        }
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#172237",
        plot_bgcolor="#172237",
        showlegend=False
    )

    st.plotly_chart(fig)
    
st.divider()

st.subheader("Export Data")

export_data = filtered_df.drop(
    columns=["customer_id", "order_id"],
    errors="ignore"
)

csv = export_data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="zippto_filtered_data.csv",
    mime="text/csv"
)