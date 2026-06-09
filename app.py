import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset
# Ensure the CSV file is in the same directory as this script
df = pd.read_csv("StudentsPerformance.csv")
columns = df.columns.tolist()

st.title("Student Performance Analysis Dashboard")

# Chart 1: Histogram
st.subheader("1. Distribution Analysis (Histogram)")
hist_x = st.selectbox("Select column for Histogram:", columns, key="hist_x")
fig1, ax1 = plt.subplots()
sns.histplot(df[hist_x], kde=True, ax=ax1)
ax1.set_xlabel(hist_x)
ax1.set_ylabel("Frequency")
st.pyplot(fig1)

# Chart 2: Bar Chart
st.subheader("2. Comparative Analysis (Bar Chart)")
bar_x = st.selectbox("Select X-axis for Bar Chart:", columns, key="bar_x")
bar_y = st.selectbox("Select Y-axis for Bar Chart:", columns, key="bar_y")
fig2, ax2 = plt.subplots()
sns.barplot(x=bar_x, y=bar_y, data=df, ax=ax2)
ax2.set_xlabel(bar_x)
ax2.set_ylabel(f"Average of {bar_y}")
st.pyplot(fig2)

# Chart 3: Scatter Plot
st.subheader("3. Correlation Analysis (Scatter Plot)")
scat_x = st.selectbox("Select X-axis for Scatter Plot:", columns, key="scat_x")
scat_y = st.selectbox("Select Y-axis for Scatter Plot:", columns, key="scat_y")
fig3, ax3 = plt.subplots()
sns.scatterplot(x=scat_x, y=scat_y, data=df, ax=ax3)
ax3.set_xlabel(scat_x)
ax3.set_ylabel(scat_y)
st.pyplot(fig3)

# Data Preview
st.subheader("Raw Data Preview")
st.write(df.head())