import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Smart Home Energy Monitor",
    layout="wide"
)

st.title("⚡ Smart Home Energy Monitoring System")

df = pd.read_csv("data/energy_data.csv")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Voltage",
    f"{df['Voltage'].iloc[-1]} V"
)

col2.metric(
    "Current",
    f"{df['Current'].iloc[-1]} A"
)

col3.metric(
    "Power",
    f"{df['Power'].iloc[-1]} W"
)

col4.metric(
    "Cost",
    f"₹{df['Cost'].sum():.2f}"
)

st.subheader("Power Consumption")

fig = px.line(
    df,
    x="Timestamp",
    y="Power"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Energy Usage")

fig2 = px.bar(
    df,
    x="Timestamp",
    y="Energy"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Alert Status")

st.dataframe(
    df.tail(10)
)