
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Academic Performance Dashboard")
st.write("Explore student academic performance and learning patterns.")

df = pd.read_csv("cleaned_dataset.csv")

# Sidebar filter
st.sidebar.header("Dashboard Filters")

gender = st.sidebar.selectbox(
    "Select Gender",
    ["All", "F", "M"]
)

if gender != "All":
    data = df[df["sex"] == gender]
else:
    data = df.copy()

# Summary metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Students", len(data))
col2.metric("Average Final Grade", round(data["G3"].mean(), 2))
col3.metric("Highest Final Grade", int(data["G3"].max()))

st.divider()

# Grade distribution
st.subheader("Final Grade Distribution")

fig1 = px.histogram(
    data, x="G3", nbins=10,
    title="Distribution of Final Grades"
)
st.plotly_chart(fig1, use_container_width=True)

# Study time analysis
col1, col2 = st.columns(2)

with col1:
    fig2 = px.box(
        data, x="studytime", y="G3",
        title="Study Time vs Final Grades"
    )
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    fig3 = px.scatter(
        data, x="absences", y="G3",
        title="Absences vs Final Grades"
    )
    st.plotly_chart(fig3, use_container_width=True)

# Performance categories
st.subheader("Student Performance Categories")

fig4 = px.pie(
    data,
    names="Performance",
    title="Performance Distribution"
)
st.plotly_chart(fig4, use_container_width=True)

st.subheader("Student Dataset")
st.dataframe(data, use_container_width=True)

st.success("Dashboard loaded successfully!")
