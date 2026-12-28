import pandas as pd
import plotly.express as px
import streamlit as st

# Page setup (must be the first Streamlit command)
st.set_page_config(page_title="E-commerce Sales Dashboard", layout="wide")


# Load the cleaned data. The cache stops it re-reading the file on every click.
@st.cache_data
def load_data():
    return pd.read_csv("ecommerce_clean.csv")


df = load_data()

# Sidebar filters. Leaving a box empty means "show everything".
st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()))
channels = st.sidebar.multiselect("Sales channel", sorted(df["SalesChannel"].unique()))

if regions:
    df = df[df["Region"].isin(regions)]
if categories:
    df = df[df["Category"].isin(categories)]
if channels:
    df = df[df["SalesChannel"].isin(channels)]

st.title("E-commerce Sales Dashboard")

# If no orders match the filters, say so and stop here
if df.empty:
    st.warning("No orders match these filters. Try removing one.")
    st.stop()

# The four headline numbers
revenue = df["Revenue"].sum()
orders = df["OrderID"].nunique()
customers = df["CustomerID"].nunique()
avg_order_value = revenue / orders

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total revenue", f"${revenue:,.0f}")
col2.metric("Orders", f"{orders:,}")
col3.metric("Customers", f"{customers:,}")
col4.metric("Average order value", f"${avg_order_value:,.2f}")


# ---------- Helper functions ----------

def money(value, decimals=0):
    # The backslash stops Streamlit from reading $ signs as maths
    return f"\\${value:,.{decimals}f}"


def unknown_last(data, column):
    # Biggest bar first, with "Unknown" always at the end
    data = data.sort_values("Value", ascending=False)
    is_unknown = data[column] == "Unknown"
    return pd.concat([data[~is_unknown], data[is_unknown]])


def bar_chart(data, column, title, label_format, axis_format):
    chart = px.bar(data, x=column, y="Value", title=title)
    chart.update_traces(
        texttemplate="%{y:" + label_format + "}", textposition="outside", cliponaxis=False
    )
    chart.update_layout(xaxis_title=None, yaxis_title=None, yaxis_tickformat=axis_format, height=380)
    return chart


def summarise(column, how="sum"):
    # Total ("sum") or average ("mean") revenue for each group
    data = df.groupby(column)["Revenue"].agg(how).reset_index(name="Value")
    return unknown_last(data, column)


# ---------- Products ----------

product_revenue = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
top_products = product_revenue.head(10).sort_values().reset_index()

fig = px.bar(
    top_products,
    x="Revenue",
    y="Product",
    orientation="h",
    title="Top products by revenue",
)
fig.update_layout(xaxis_tickprefix="$", xaxis_title=None, yaxis_title=None)
st.plotly_chart(fig)

best = product_revenue.index[0]
revenue_share = product_revenue.iloc[0] / revenue
order_share = (df["Product"] == best).mean()
st.write(
    f"**{best}** brings in the most revenue: {revenue_share:.1%} of the total, "
    f"from {order_share:.1%} of orders."
)

# ---------- Region and sales channel ----------

left, right = st.columns(2)

with left:
    region_data = summarise("Region")
    st.plotly_chart(bar_chart(region_data, "Region", "Revenue by region", "$,.0f", "$~s"))
    top = region_data.iloc[0]
    st.write(f"**{top['Region']}** leads with {money(top['Value'])}, {top['Value'] / revenue:.1%} of revenue.")

with right:
    channel_data = summarise("SalesChannel")
    st.plotly_chart(bar_chart(channel_data, "SalesChannel", "Revenue by sales channel", "$,.0f", "$~s"))
    top = channel_data.iloc[0]
    st.write(f"**{top['SalesChannel']}** leads with {money(top['Value'])}, {top['Value'] / revenue:.1%} of revenue.")

# ---------- Customer type ----------

left, right = st.columns(2)

with left:
    type_data = summarise("CustomerType")
    st.plotly_chart(bar_chart(type_data, "CustomerType", "Revenue by customer type", "$,.0f", "$~s"))
    top = type_data.iloc[0]
    st.write(f"**{top['CustomerType']}** customers bring in {top['Value'] / revenue:.1%} of revenue.")

with right:
    type_avg = summarise("CustomerType", how="mean")
    st.plotly_chart(
        bar_chart(type_avg, "CustomerType", "Average order value by customer type", "$,.2f", "$~s")
    )
    known = type_avg[type_avg["CustomerType"] != "Unknown"]
    if len(known) > 1:
        high, low = known.iloc[0], known.iloc[-1]
        st.write(
            f"The average order runs from {money(low['Value'], 2)} ({low['CustomerType']}) "
            f"to {money(high['Value'], 2)} ({high['CustomerType']})."
        )

# ---------- Returns ----------

st.header("Returns")

returned = df["Returned"] == "Yes"
returned_revenue = df.loc[returned, "Revenue"].sum()
return_rate = returned.mean()

col1, col2, col3 = st.columns(3)
col1.metric("Return rate", f"{return_rate:.1%}")
col2.metric("Revenue from returned orders", f"${returned_revenue:,.0f}")
col3.metric("Revenue after returns", f"${revenue - returned_revenue:,.0f}")

return_data = returned.groupby(df["Category"]).mean().reset_index(name="Value")
return_data = unknown_last(return_data, "Category")
st.plotly_chart(bar_chart(return_data, "Category", "Return rate by category", ".1%", ".0%"))
st.write(
    f"{returned.sum():,} of {len(df):,} orders were returned. "
    f"Taking them out lowers revenue by {returned_revenue / revenue:.1%}."
)

# ---------- Notes ----------

st.divider()
st.caption(
    "Notes: revenue is after discounts. There is no trend over time because about 75% of order dates "
    "were lost in the source file. Unknown means the value was missing. Some customers appear under "
    "more than one customer type."
)
