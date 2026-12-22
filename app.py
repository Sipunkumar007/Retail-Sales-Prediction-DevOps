from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.analytics import (
    calculate_kpis,
    category_summary,
    executive_insights,
    operational_signals,
    percentage_delta,
    percentage_point_delta,
    promotion_summary,
    revenue_trend,
    store_scorecard,
)
from src.data_processing import (
    apply_date_filter,
    apply_dimension_filters,
    load_and_prepare_data,
)


st.set_page_config(
    page_title="Retail Intelligence and Sales Prediction System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

DEFAULT_DATA_FILE = Path(__file__).parent / "Retail_Dataset_Rupees_4000_Clean.csv"


@st.cache_data(show_spinner=False)
def load_data(file_source):
    return load_and_prepare_data(file_source)

@st.cache_resource
def load_ml_model():
    model_path = Path(__file__).parent / "sales_model.pkl"
    return joblib.load(model_path)

def inr(value: float, decimals: int = 0) -> str:
    return f"₹{value:,.{decimals}f}"


def pct(value: float, decimals: int = 1) -> str:
    return f"{value:,.{decimals}f}%"


def metric_delta(value: float | None, suffix: str = "%") -> str | None:
    if value is None or not np.isfinite(value):
        return None
    return f"{value:+.1f}{suffix}"


def style_figure(figure, height: int = 390):
    figure.update_layout(
        height=height,
        margin=dict(l=20, r=20, t=55, b=20),
        legend_title_text="",
        hoverlabel=dict(namelength=-1),
    )
    return figure


def dataframe_for_display(data: pd.DataFrame) -> pd.DataFrame:
    display = data.copy()
    for column in display.columns:
        if pd.api.types.is_datetime64_any_dtype(display[column]):
            display[column] = display[column].dt.strftime("%d-%b-%Y")
    return display


def build_management_summary(data: pd.DataFrame, start_date, end_date) -> str:
    kpis = calculate_kpis(data)
    insights = executive_insights(data)
    lines = [
        "RETAIL SALES MANAGEMENT SUMMARY",
        "=" * 36,
        f"Reporting period: {pd.Timestamp(start_date):%d %b %Y} to {pd.Timestamp(end_date):%d %b %Y}",
        f"Revenue: {inr(kpis.revenue, 2)}",
        f"Transactions: {kpis.transactions:,}",
        f"Units sold: {kpis.units:,}",
        f"Average order value: {inr(kpis.average_order_value, 2)}",
        f"Average discount: {pct(kpis.average_discount, 2)}",
        "",
        "KEY OBSERVATIONS",
    ]
    lines.extend(f"- {item}" for item in insights)
    lines.extend(
        [
            "",
            "MANAGEMENT NOTE",
            "The findings are descriptive and indicate observed associations, not causal impact.",
        ]
    )
    return "\n".join(lines)


st.markdown(
    """
    <style>
    .block-container {padding-top: 1.3rem; padding-bottom: 2rem;}
    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #E5E7EB;
        padding: 14px 16px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }
    .dashboard-header {
        background: linear-gradient(110deg, #153A5B, #286A9E);
        color: white;
        padding: 22px 26px;
        border-radius: 14px;
        margin-bottom: 18px;
    }
    .dashboard-header h1 {margin: 0; font-size: 2rem;}
    .dashboard-header p {margin: 7px 0 0 0; opacity: 0.9;}
    .insight-card {
        background: white;
        border-left: 4px solid #1F4E78;
        border-radius: 8px;
        padding: 12px 15px;
        margin: 8px 0;
        border-top: 1px solid #E5E7EB;
        border-right: 1px solid #E5E7EB;
        border-bottom: 1px solid #E5E7EB;
    }
    .section-note {color: #5B6573; font-size: 0.92rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="dashboard-header">
      <h1>Retail Intelligence and Sales Prediction System</h1>
      <p>Executive sales, product, store, promotion and inventory analytics</p>
    </div>
    """,
    unsafe_allow_html=True,
)

uploaded_file = st.sidebar.file_uploader(
    "Upload retail CSV",
    type=["csv"],
    help="The uploaded file must follow the project data schema.",
)

try:
    data_source = uploaded_file if uploaded_file is not None else DEFAULT_DATA_FILE
    df, quality_report = load_data(data_source)
except Exception as error:
    st.error(f"The dataset could not be loaded. {error}")
    st.stop()

st.sidebar.markdown("### Dashboard filters")
minimum_date = df["Sale_Date"].min().date()
maximum_date = df["Sale_Date"].max().date()
default_start_date = max(
    minimum_date,
    (pd.Timestamp(maximum_date) - pd.Timedelta(days=89)).date(),
)
selected_dates = st.sidebar.date_input(
    "Reporting period",
    value=(default_start_date, maximum_date),
    min_value=minimum_date,
    max_value=maximum_date,
)

regions = sorted(df["Region"].dropna().unique().tolist())
categories = sorted(df["Product_Category"].dropna().unique().tolist())
channels = sorted(df["Sales_Channel"].dropna().unique().tolist())
stores = sorted(df["Store_ID"].dropna().unique().tolist())
promotions = sorted(df["Promotion_Type"].dropna().unique().tolist())

selected_regions = st.sidebar.multiselect("Region", regions, default=regions)
selected_categories = st.sidebar.multiselect("Product category", categories, default=categories)
selected_channels = st.sidebar.multiselect("Sales channel", channels, default=channels)
selected_stores = st.sidebar.multiselect("Store", stores, default=stores)
selected_promotions = st.sidebar.multiselect("Promotion", promotions, default=promotions)
compare_previous = st.sidebar.toggle("Compare with previous period", value=True)

if not all(
    [
        selected_regions,
        selected_categories,
        selected_channels,
        selected_stores,
        selected_promotions,
    ]
):
    st.warning("Select at least one value in every sidebar filter.")
    st.stop()

if not isinstance(selected_dates, (tuple, list)) or len(selected_dates) != 2:
    st.info("Select both a start date and an end date.")
    st.stop()

start_date, end_date = map(pd.Timestamp, selected_dates)
if start_date > end_date:
    st.error("The start date must be before the end date.")
    st.stop()

dimension_df = apply_dimension_filters(
    df,
    selected_regions,
    selected_categories,
    selected_channels,
    selected_stores,
    selected_promotions,
)
filtered_df = apply_date_filter(dimension_df, start_date, end_date)

period_days = (end_date - start_date).days + 1
previous_end = start_date - pd.Timedelta(days=1)
previous_start = previous_end - pd.Timedelta(days=period_days - 1)
previous_df = apply_date_filter(dimension_df, previous_start, previous_end)

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

current_kpis = calculate_kpis(filtered_df)
previous_kpis = calculate_kpis(previous_df)

revenue_delta = percentage_delta(current_kpis.revenue, previous_kpis.revenue) if compare_previous else None
transaction_delta = percentage_delta(current_kpis.transactions, previous_kpis.transactions) if compare_previous else None
units_delta = percentage_delta(current_kpis.units, previous_kpis.units) if compare_previous else None
aov_delta = percentage_delta(current_kpis.average_order_value, previous_kpis.average_order_value) if compare_previous else None
discount_delta = percentage_point_delta(current_kpis.average_discount, previous_kpis.average_discount) if compare_previous and not previous_df.empty else None

caption = (
    f"Showing {len(filtered_df):,} records from {start_date:%d %b %Y} to {end_date:%d %b %Y}."
)
if compare_previous:
    if previous_df.empty:
        caption += " Previous-period data is unavailable for the selected filters."
    else:
        caption += f" KPI deltas compare against {previous_start:%d %b %Y} to {previous_end:%d %b %Y}."
st.caption(caption)

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Revenue", inr(current_kpis.revenue), metric_delta(revenue_delta))
k2.metric("Transactions", f"{current_kpis.transactions:,}", metric_delta(transaction_delta))
k3.metric("Units sold", f"{current_kpis.units:,}", metric_delta(units_delta))
k4.metric("Average order value", inr(current_kpis.average_order_value, 2), metric_delta(aov_delta))
k5.metric(
    "Average discount",
    pct(current_kpis.average_discount, 2),
    metric_delta(discount_delta, " pp"),
    delta_color="inverse",
)

(
    overview_tab,
    product_tab,
    operations_tab,
    channel_tab,
    quality_tab,
    prediction_tab,
) = st.tabs(
    [
        "Executive Overview",
        "Product & Region",
        "Stores & Inventory",
        "Promotions & Channels",
        "Data Quality & Export",
        "Sales Prediction",
    ]
)

with overview_tab:
    trend = revenue_trend(filtered_df, start_date, end_date)
    left, right = st.columns([1.65, 1])

    with left:
        trend_fig = px.line(
            trend,
            x="Sale_Date",
            y="Revenue",
            markers=True,
            title="Revenue Trend",
            labels={"Sale_Date": "Period", "Revenue": "Revenue (INR)"},
        )
        trend_fig.update_yaxes(tickprefix="₹", separatethousands=True)
        st.plotly_chart(style_figure(trend_fig, 410), use_container_width=True)

    with right:
        category_data = category_summary(filtered_df)
        category_fig = px.treemap(
            category_data,
            path=["Product_Category"],
            values="Revenue",
            title="Revenue Mix by Category",
            hover_data={"Revenue": ":,.2f", "Revenue_Share_Pct": ":.1f"},
        )
        st.plotly_chart(style_figure(category_fig, 410), use_container_width=True)

    st.subheader("Executive Insights")
    insights = executive_insights(filtered_df)
    insight_columns = st.columns(2)
    for index, insight in enumerate(insights):
        with insight_columns[index % 2]:
            st.markdown(f'<div class="insight-card">{insight}</div>', unsafe_allow_html=True)

    total_revenue = filtered_df["Sales_Amount"].sum()
    online_revenue = filtered_df.loc[
        filtered_df["Sales_Channel"].str.lower().eq("online"), "Sales_Amount"
    ].sum()
    promoted_revenue = filtered_df.loc[filtered_df["Has_Promotion"], "Sales_Amount"].sum()
    audit_attention_rate = filtered_df["Audit_Attention"].mean() * 100
    median_inventory_ratio = filtered_df["Inventory_To_Units"].replace([np.inf, -np.inf], np.nan).median()

    st.subheader("Business Health Indicators")
    h1, h2, h3, h4 = st.columns(4)
    h1.metric("Online revenue share", pct(online_revenue / total_revenue * 100 if total_revenue else 0))
    h2.metric("Promotion revenue share", pct(promoted_revenue / total_revenue * 100 if total_revenue else 0))
    h3.metric("Audit attention rate", pct(audit_attention_rate))
    h4.metric("Median inventory-to-units", f"{median_inventory_ratio:.2f}x")
    st.markdown(
        '<p class="section-note">Inventory-to-units is an operational proxy based on transaction-level inventory records; it is not a formal inventory turnover ratio.</p>',
        unsafe_allow_html=True,
    )

with product_tab:
    summary = category_summary(filtered_df)
    left, right = st.columns(2)

    with left:
        category_bar = px.bar(
            summary,
            x="Revenue",
            y="Product_Category",
            orientation="h",
            title="Category Revenue Ranking",
            text_auto=".2s",
            labels={"Revenue": "Revenue (INR)", "Product_Category": "Category"},
        )
        category_bar.update_layout(yaxis={"categoryorder": "total ascending"})
        category_bar.update_xaxes(tickprefix="₹", separatethousands=True)
        st.plotly_chart(style_figure(category_bar), use_container_width=True)

    with right:
        bubble = px.scatter(
            summary,
            x="Average_Discount",
            y="Average_Order_Value",
            size="Revenue",
            hover_name="Product_Category",
            title="Category Positioning: Discount, AOV and Revenue",
            labels={
                "Average_Discount": "Average Discount (%)",
                "Average_Order_Value": "Average Order Value (INR)",
            },
        )
        bubble.update_yaxes(tickprefix="₹", separatethousands=True)
        st.plotly_chart(style_figure(bubble), use_container_width=True)

    region_category = (
        filtered_df.groupby(["Region", "Product_Category"], as_index=False)["Sales_Amount"]
        .sum()
        .rename(columns={"Sales_Amount": "Revenue"})
    )
    stacked = px.bar(
        region_category,
        x="Region",
        y="Revenue",
        color="Product_Category",
        title="Regional Revenue Composition",
        labels={"Revenue": "Revenue (INR)"},
    )
    stacked.update_yaxes(tickprefix="₹", separatethousands=True)
    st.plotly_chart(style_figure(stacked, 430), use_container_width=True)

    display_summary = summary.rename(
        columns={
            "Product_Category": "Product Category",
            "Average_Discount": "Average Discount (%)",
            "Average_Inventory": "Average Inventory",
            "Revenue_Share_Pct": "Revenue Share (%)",
            "Average_Order_Value": "Average Order Value",
        }
    ).round(2)
    st.subheader("Category Performance Table")
    st.dataframe(display_summary, use_container_width=True, hide_index=True)

with operations_tab:
    scorecard = store_scorecard(filtered_df)
    left, right = st.columns(2)

    with left:
        store_chart = px.bar(
            scorecard,
            x="Store_ID",
            y="Revenue",
            color="Region",
            title="Store Revenue Ranking",
            text_auto=".2s",
            labels={"Store_ID": "Store", "Revenue": "Revenue (INR)"},
        )
        store_chart.update_yaxes(tickprefix="₹", separatethousands=True)
        st.plotly_chart(style_figure(store_chart), use_container_width=True)

    with right:
        inventory_scatter = px.scatter(
            filtered_df,
            x="Inventory_Level",
            y="Units_Sold",
            size="Sales_Amount",
            color="Store_ID",
            hover_data=["Transaction_ID", "Product_Category", "Region"],
            title="Inventory and Demand Signals",
            labels={"Inventory_Level": "Inventory Level", "Units_Sold": "Units Sold"},
        )
        st.plotly_chart(style_figure(inventory_scatter), use_container_width=True)

    display_scorecard = scorecard.rename(
        columns={
            "Store_ID": "Store",
            "Average_Inventory": "Average Inventory",
            "Total_Footfall": "Total Footfall",
            "Audit_Attention_Rate": "Audit Attention Rate (%)",
            "Revenue_Per_Footfall": "Revenue per Footfall",
            "Average_Order_Value": "Average Order Value",
        }
    ).round(2)
    st.subheader("Store Scorecard")
    st.dataframe(display_scorecard, use_container_width=True, hide_index=True)

    signals = operational_signals(filtered_df)
    st.subheader("Operational Exception Signals")
    st.caption(
        "Signals are generated using quartile-based rules within the current filter selection. They are screening indicators, not final management decisions."
    )
    if signals.empty:
        st.success("No exception signals were identified for the selected period.")
    else:
        signal_counts = signals["Signal"].value_counts().rename_axis("Signal").reset_index(name="Records")
        signal_fig = px.bar(signal_counts, x="Signal", y="Records", title="Exception Signal Count")
        st.plotly_chart(style_figure(signal_fig, 320), use_container_width=True)
        st.dataframe(dataframe_for_display(signals.head(100)), use_container_width=True, hide_index=True)

    audit_counts = (
        filtered_df["Internal_Audit_Remark"].value_counts().rename_axis("Audit Remark").reset_index(name="Records")
    )
    audit_fig = px.bar(
        audit_counts,
        x="Records",
        y="Audit Remark",
        orientation="h",
        title="Internal Audit Remark Distribution",
    )
    audit_fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(style_figure(audit_fig, 340), use_container_width=True)

with channel_tab:
    promo_summary = promotion_summary(filtered_df)
    left, right = st.columns(2)

    with left:
        promo_fig = px.bar(
            promo_summary,
            x="Promotion_Type",
            y="Average_Transaction",
            title="Observed Average Transaction by Promotion",
            text_auto=".2s",
            labels={"Promotion_Type": "Promotion", "Average_Transaction": "Average Transaction (INR)"},
        )
        promo_fig.update_yaxes(tickprefix="₹", separatethousands=True)
        st.plotly_chart(style_figure(promo_fig), use_container_width=True)

    with right:
        channel_summary = (
            filtered_df.groupby("Sales_Channel", as_index=False)["Sales_Amount"]
            .sum()
            .rename(columns={"Sales_Amount": "Revenue"})
        )
        channel_fig = px.pie(
            channel_summary,
            names="Sales_Channel",
            values="Revenue",
            hole=0.55,
            title="Revenue Contribution by Channel",
        )
        st.plotly_chart(style_figure(channel_fig), use_container_width=True)

    left, right = st.columns(2)
    with left:
        payment_summary = (
            filtered_df.groupby("Payment_Method", as_index=False)
            .agg(Transactions=("Transaction_ID", "nunique"), Revenue=("Sales_Amount", "sum"))
        )
        payment_fig = px.bar(
            payment_summary,
            x="Payment_Method",
            y="Transactions",
            title="Payment Method Usage",
            text_auto=True,
            labels={"Payment_Method": "Payment Method"},
        )
        st.plotly_chart(style_figure(payment_fig), use_container_width=True)

    with right:
        discount_data = filtered_df.copy()
        discount_data["Discount_Band"] = pd.cut(
            discount_data["Discount_Pct"],
            bins=[-0.01, 0, 10, 20, 100],
            labels=["No discount", "1–10%", "11–20%", "Above 20%"],
        )
        discount_summary = (
            discount_data.groupby("Discount_Band", observed=False, as_index=False)
            .agg(Revenue=("Sales_Amount", "sum"), Average_Transaction=("Sales_Amount", "mean"))
        )
        discount_fig = px.bar(
            discount_summary,
            x="Discount_Band",
            y="Revenue",
            title="Revenue by Discount Band",
            text_auto=".2s",
            labels={"Discount_Band": "Discount Band", "Revenue": "Revenue (INR)"},
        )
        discount_fig.update_yaxes(tickprefix="₹", separatethousands=True)
        st.plotly_chart(style_figure(discount_fig), use_container_width=True)

    holiday_summary = (
        filtered_df.groupby("Holiday_Flag", as_index=False)
        .agg(
            Revenue=("Sales_Amount", "sum"),
            Average_Transaction=("Sales_Amount", "mean"),
            Transactions=("Transaction_ID", "nunique"),
        )
    )
    holiday_fig = go.Figure()
    holiday_fig.add_bar(
        x=holiday_summary["Holiday_Flag"],
        y=holiday_summary["Revenue"],
        name="Revenue",
    )
    holiday_fig.add_scatter(
        x=holiday_summary["Holiday_Flag"],
        y=holiday_summary["Average_Transaction"],
        name="Average Transaction",
        mode="lines+markers",
        yaxis="y2",
    )
    holiday_fig.update_layout(
        title="Holiday vs Non-Holiday Performance",
        yaxis=dict(title="Revenue (INR)", tickprefix="₹"),
        yaxis2=dict(title="Average Transaction (INR)", overlaying="y", side="right", tickprefix="₹"),
    )
    st.plotly_chart(style_figure(holiday_fig, 400), use_container_width=True)

    display_promo = promo_summary.rename(
        columns={
            "Promotion_Type": "Promotion",
            "Average_Transaction": "Average Transaction",
            "Average_Discount": "Average Discount (%)",
            "Observed_AOV_Uplift_Pct": "Observed AOV Uplift vs No Promo (%)",
        }
    ).round(2)
    st.subheader("Promotion Performance Table")
    st.dataframe(display_promo, use_container_width=True, hide_index=True)
    st.caption("Observed promotion uplift is descriptive and does not prove that the promotion caused the difference.")

with quality_tab:
    st.subheader("Source Data Health")
    q1, q2, q3, q4, q5 = st.columns(5)
    q1.metric("Quality score", pct(quality_report.quality_score))
    q2.metric("Source rows", f"{quality_report.source_rows:,}")
    q3.metric("Duplicate rows", f"{quality_report.duplicate_rows:,}")
    q4.metric("Missing cells", f"{quality_report.missing_cells:,}")
    q5.metric("Rows removed", f"{quality_report.removed_rows:,}")

    data_quality = pd.DataFrame(
        {
            "Column": df.columns,
            "Data Type": [str(df[column].dtype) for column in df.columns],
            "Missing Values": [int(df[column].isna().sum()) for column in df.columns],
            "Unique Values": [int(df[column].nunique(dropna=True)) for column in df.columns],
        }
    )
    st.dataframe(data_quality, use_container_width=True, hide_index=True)

    st.subheader("Filtered Data Preview")
    st.dataframe(
        dataframe_for_display(filtered_df.head(500)),
        use_container_width=True,
        hide_index=True,
        height=420,
    )
    if len(filtered_df) > 500:
        st.caption("The preview shows the first 500 filtered rows. The download contains all filtered rows.")

    csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")
    management_summary = build_management_summary(filtered_df, start_date, end_date)
    download1, download2 = st.columns(2)
    with download1:
        st.download_button(
            "Download filtered data",
            data=csv_data,
            file_name="filtered_retail_sales.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with download2:
        st.download_button(
            "Download management summary",
            data=management_summary.encode("utf-8"),
            file_name="retail_management_summary.txt",
            mime="text/plain",
            use_container_width=True,
        )

st.sidebar.markdown("---")
st.sidebar.markdown("### Data status")
st.sidebar.caption(
    f"Source: {'Uploaded CSV' if uploaded_file is not None else 'Bundled project dataset'}\n\n"
    f"Filtered rows: {len(filtered_df):,} / {len(df):,}\n\n"
    f"Data quality score: {quality_report.quality_score:.1f}%"
)
with prediction_tab:
    st.header("Retail Sales Prediction")
    st.write(
        "Enter transaction details to estimate the sales amount "
        "using the trained Random Forest model."
    )

    model = load_ml_model()

    with st.form("sales_prediction_form"):

        col1, col2 = st.columns(2)

        with col1:
            store = st.selectbox("Store", stores)
            region = st.selectbox("Region", regions)
            category = st.selectbox("Product Category", categories)
            units = st.number_input(
                "Units Sold", min_value=1, value=5
            )
            price = st.number_input(
                "Unit Price (₹)", min_value=0.0, value=500.0
            )
            discount = st.number_input(
                "Discount (%)", min_value=0.0, max_value=100.0,
                value=5.0
            )
            promotion = st.selectbox(
                "Promotion", promotions
            )

        with col2:
            payment = st.selectbox(
                "Payment Method",
                sorted(df["Payment_Method"].unique())
            )
            channel = st.selectbox(
                "Sales Channel", channels
            )
            holiday = st.selectbox(
                "Holiday", ["Yes", "No"]
            )
            footfall = st.number_input(
                "Store Footfall", min_value=0, value=100
            )
            online_orders = st.number_input(
                "Online Orders", min_value=0, value=10
            )
            inventory = st.number_input(
                "Inventory Level", min_value=0, value=50
            )
            sale_date = st.date_input("Sale Date")

        predict_button = st.form_submit_button(
            "Predict Sales"
        )

    if predict_button:

        input_data = pd.DataFrame([{
            "Store_ID": store,
            "Region": region,
            "Product_Category": category,
            "Units_Sold": units,
            "Unit_Price": price,
            "Discount_Pct": discount,
            "Promotion_Type": promotion,
            "Payment_Method": payment,
            "Sales_Channel": channel,
            "Holiday_Flag": holiday,
            "Store_Footfall": footfall,
            "Online_Orders": online_orders,
            "Inventory_Level": inventory,
            "Sale_Month": sale_date.month,
            "Sale_Day": sale_date.day,
            "Sale_Weekday": sale_date.weekday()
        }])

        prediction = model.predict(input_data)[0]

        st.success("Sales prediction completed!")

        st.metric(
            "Predicted Sales Amount",
            f"₹{prediction:,.2f}"
        )