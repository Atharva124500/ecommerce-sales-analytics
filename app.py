import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="E-Commerce Analytics", page_icon="📊", layout="wide")
@st.cache_data
def load():
    d=pd.read_csv("data/ecommerce_sales.csv",parse_dates=["date"])
    d["month"]=d["date"].dt.strftime("%b")
    return d
df=load()
st.title("📊 E-Commerce Sales Analytics Dashboard")

with st.sidebar:
    st.header("Filters")
    cats=st.multiselect("Category",sorted(df.category.unique()),default=list(df.category.unique()))
    regs=st.multiselect("Region",sorted(df.region.unique()),default=list(df.region.unique()))
    segs=st.multiselect("Segment",sorted(df.segment.unique()),default=list(df.segment.unique()))

d=df[df.category.isin(cats)&df.region.isin(regs)&df.segment.isin(segs)]
a,b,c,e=st.columns(4)
a.metric("Total Sales",f"${d.sales.sum():,.0f}")
b.metric("Total Profit",f"${d.profit.sum():,.0f}")
c.metric("Orders",f"{d.order_id.nunique():,}")
e.metric("Units Sold",f"{d.quantity.sum():,}")

monthly=d.groupby("month",as_index=False).sales.sum()
order=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
monthly["month"]=pd.Categorical(monthly.month,categories=order,ordered=True)
monthly=monthly.sort_values("month")
left,right=st.columns(2)
with left: st.plotly_chart(px.line(monthly,x="month",y="sales",markers=True,title="Monthly Sales"),use_container_width=True)
with right:
    cat=d.groupby("category",as_index=False).sales.sum()
    st.plotly_chart(px.bar(cat,x="category",y="sales",title="Sales by Category"),use_container_width=True)
left,right=st.columns(2)
with left:
    reg=d.groupby("region",as_index=False).sales.sum()
    st.plotly_chart(px.pie(reg,names="region",values="sales",title="Sales by Region"),use_container_width=True)
with right:
    top=d.groupby("product",as_index=False).profit.sum().nlargest(10,"profit")
    st.plotly_chart(px.bar(top,x="profit",y="product",orientation="h",title="Top Products by Profit"),use_container_width=True)
st.subheader("Filtered Data")
st.dataframe(d.sort_values("date",ascending=False),use_container_width=True)
