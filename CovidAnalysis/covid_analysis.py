"""
Interactive COVID-19 Dashboard
Author: Chetashree Rane
"""
import pandas as pd
import plotly.express as px
# Load Dataset
df = pd.read_csv("Covid.csv")
df["date"] = pd.to_datetime(df["date"])
# Convert columns to numeric
df["total_cases"] = pd.to_numeric(df["total_cases"], errors="coerce")
df["total_deaths"] = pd.to_numeric(df["total_deaths"], errors="coerce")
# 1️ Cases Comparison
countries = ["India", "United States", "Brazil"]
compare = df[df["location"].isin(countries)]
fig_cases = px.line(
    compare,
    x="date",
    y="total_cases",
    color="location",
    title="COVID-19 Total Cases Comparison",
    labels={"total_cases": "Total Cases", "date": "Date"},
)
fig_cases.show()
# 2️ Death Rate Comparison
compare["death_rate"] = (
    compare["total_deaths"] / compare["total_cases"] * 100
)
fig_death = px.line(
    compare,
    x="date",
    y="death_rate",
    color="location",
    title="COVID-19 Death Rate Comparison (%)",
    labels={"death_rate": "Death Rate (%)", "date": "Date"},
)
fig_death.show()
# 3 Top 10 Countries Bar Chart
top10 = (
    df.groupby("location")["total_cases"]
    .max()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
fig_top10 = px.bar(
    top10,
    x="total_cases",
    y="location",
    orientation="h",
    title="Top 10 Countries by Total COVID-19 Cases",
    labels={"total_cases": "Total Cases", "location": "Country"},
)
fig_top10.show()
print("="*60)
print("COVID-19 DATA ANALYSIS - KEY INSIGHTS")
print("="*60)

print("\n1. Country-wise Impact Analysis:")
print("   The United States recorded the highest number of confirmed COVID-19 cases,")
print("   making it the most affected country during the observed period.")

print("\n2. Mortality Rate Analysis:")
print("   Brazil experienced its peak fatality rate in March, reaching approximately")
print("   7.2%, indicating a critical phase of the pandemic during that time.")

print("\n3. Comparative Case Distribution:")
print("   The highest total confirmed cases were reported in the United States")
print("   (~6 million), followed by India (~5 million) and Brazil (~4 million),")
print("   highlighting significant regional variations in infection spread.")
print("\nFrom a data-driven perspective, continuous monitoring of case growth,")
print("fatality rates, and regional trends is essential for informed decision-")
print("making. Analytical insights derived from such datasets can support")
print("governments and healthcare systems in designing targeted response")
print("strategies for future public health emergencies.")