import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Student Performance Analysis")
st.write("Student academic performance dashboard")

@st.cache_data
def load_data():
    return pd.read_csv("students.csv")

data = load_data()

required = ["Student_ID", "Name", "Maths", "Science", "English"]
if not all(col in data.columns for col in required):
    st.error("Please check the columns in students.csv")
    st.stop()

data["Total_Marks"] = data[["Maths", "Science", "English"]].sum(axis=1)
data["Percentage"] = data["Total_Marks"] / 300 * 100

def get_category(p):
    if p >= 80:
        return "Excellent"
    elif p >= 60:
        return "Good"
    elif p >= 40:
        return "Average"
    return "Poor"

data["Performance"] = data["Percentage"].apply(get_category)

data["Result"] = np.where(
    (data["Maths"] >= 33) &
    (data["Science"] >= 33) &
    (data["English"] >= 33),
    "Pass", "Fail"
)

st.subheader("📌 Key Statistics")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Students", len(data))
c2.metric("Average Percentage", f"{data['Percentage'].mean():.2f}%")
c3.metric("Pass Students", (data["Result"] == "Pass").sum())
c4.metric("Fail Students", (data["Result"] == "Fail").sum())

st.divider()

st.subheader("👨‍🎓 Student Performance")
st.dataframe(data, use_container_width=True)

st.subheader("🏆 Top 3 Students")
top3 = data.nlargest(3, "Percentage")
st.dataframe(
    top3[["Student_ID", "Name", "Total_Marks", "Percentage"]],
    use_container_width=True
)

st.subheader("📈 Subject-wise Average Marks")
subjects = ["Maths", "Science", "English"]
averages = data[subjects].mean()

fig, ax = plt.subplots()
averages.plot(kind="bar", ax=ax)
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
st.pyplot(fig)
plt.close(fig)

st.subheader("📊 Student Total Marks")
fig, ax = plt.subplots()
ax.bar(data["Name"], data["Total_Marks"])
ax.set_ylabel("Total Marks")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.subheader("🎯 Performance Distribution")
counts = data["Performance"].value_counts()
fig, ax = plt.subplots()
counts.plot(kind="bar", ax=ax)
ax.set_ylabel("Number of Students")
st.pyplot(fig)
plt.close(fig)

st.subheader("📥 Download Top 3 Report")
csv = top3.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download Report",
    csv,
    "top_3_students_report.csv",
    "text/csv"
)

st.subheader("🔍 Missing Values")
st.write(data.isnull().sum())

st.success("Student Performance Dashboard Loaded Successfully!")
